from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///vosce.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    user_type = db.Column(db.String(20), default='student')  # student, evaluator
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    exam_attempts = db.relationship('ExamAttempt', backref='user', lazy=True)

class Exam(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    stations = db.relationship('Station', backref='exam', lazy=True, cascade='all, delete-orphan')
    attempts = db.relationship('ExamAttempt', backref='exam', lazy=True)

class Station(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    exam_id = db.Column(db.Integer, db.ForeignKey('exam.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    case_summary = db.Column(db.Text, nullable=False)
    patient_profile = db.Column(db.Text, nullable=False)
    clinical_condition = db.Column(db.Text, nullable=False)
    duration_minutes = db.Column(db.Integer, default=15)
    station_order = db.Column(db.Integer, nullable=False)
    
    videos = db.relationship('StationVideo', backref='station', lazy=True, cascade='all, delete-orphan')
    resources = db.relationship('StationResource', backref='station', lazy=True, cascade='all, delete-orphan')
    interactions = db.relationship('StationInteraction', backref='station', lazy=True, cascade='all, delete-orphan')
    pep_criteria = db.relationship('PEPCriteria', backref='station', lazy=True, cascade='all, delete-orphan')

class StationVideo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    station_id = db.Column(db.Integer, db.ForeignKey('station.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    video_path = db.Column(db.String(500), nullable=False)
    video_order = db.Column(db.Integer, nullable=False)
    duration_seconds = db.Column(db.Integer, nullable=False)

class StationResource(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    station_id = db.Column(db.Integer, db.ForeignKey('station.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    resource_type = db.Column(db.String(50), nullable=False)  # lab_result, medical_report, infographic, document
    file_path = db.Column(db.String(500), nullable=False)

class StationInteraction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    station_id = db.Column(db.Integer, db.ForeignKey('station.id'), nullable=False)
    interaction_type = db.Column(db.String(50), nullable=False)  # video_response, audio_response, text_response, multiple_choice
    prompt_text = db.Column(db.Text, nullable=False)
    max_response_time = db.Column(db.Integer, default=300)  # seconds
    interaction_order = db.Column(db.Integer, nullable=False)
    
    options = db.relationship('InteractionOption', backref='interaction', lazy=True, cascade='all, delete-orphan')

class InteractionOption(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    interaction_id = db.Column(db.Integer, db.ForeignKey('station_interaction.id'), nullable=False)
    option_text = db.Column(db.String(500), nullable=False)
    is_correct = db.Column(db.Boolean, default=False)
    points_value = db.Column(db.Integer, default=0)

class PEPCriteria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    station_id = db.Column(db.Integer, db.ForeignKey('station.id'), nullable=False)
    criterion_name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    weight_factor = db.Column(db.Float, default=1.0)
    max_points = db.Column(db.Integer, default=10)

class ExamAttempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    exam_id = db.Column(db.Integer, db.ForeignKey('exam.id'), nullable=False)
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    total_score = db.Column(db.Float, default=0.0)
    max_possible_score = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='in_progress')  # in_progress, completed, expired
    
    station_attempts = db.relationship('StationAttempt', backref='exam_attempt', lazy=True, cascade='all, delete-orphan')

class StationAttempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    exam_attempt_id = db.Column(db.Integer, db.ForeignKey('exam_attempt.id'), nullable=False)
    station_id = db.Column(db.Integer, db.ForeignKey('station.id'), nullable=False)
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    score = db.Column(db.Float, default=0.0)
    max_score = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='in_progress')
    
    responses = db.relationship('InteractionResponse', backref='station_attempt', lazy=True, cascade='all, delete-orphan')

class InteractionResponse(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    station_attempt_id = db.Column(db.Integer, db.ForeignKey('station_attempt.id'), nullable=False)
    interaction_id = db.Column(db.Integer, db.ForeignKey('station_interaction.id'), nullable=False)
    response_data = db.Column(db.Text)  # JSON string for various response types
    response_time_seconds = db.Column(db.Integer, default=0)
    score = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        full_name = request.form.get('full_name')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists')
            return render_template('register.html')
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            full_name=full_name
        )
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    exams = Exam.query.filter_by(is_active=True).all()
    return render_template('dashboard.html', exams=exams)

@app.route('/exam/<int:exam_id>')
@login_required
def exam_detail(exam_id):
    exam = Exam.query.get_or_404(exam_id)
    return render_template('exam_detail.html', exam=exam)

@app.route('/exam/<int:exam_id>/start')
@login_required
def start_exam(exam_id):
    exam = Exam.query.get_or_404(exam_id)
    
    # Create exam attempt
    attempt = ExamAttempt(
        user_id=current_user.id,
        exam_id=exam_id,
        max_possible_score=100.0  # This would be calculated based on PEP criteria
    )
    db.session.add(attempt)
    db.session.commit()
    
    # Redirect to first station
    first_station = Station.query.filter_by(exam_id=exam_id).order_by(Station.station_order).first()
    if first_station:
        return redirect(url_for('station_view', exam_id=exam_id, station_id=first_station.id, attempt_id=attempt.id))
    
    return redirect(url_for('dashboard'))

@app.route('/exam/<int:exam_id>/station/<int:station_id>/<int:attempt_id>')
@login_required
def station_view(exam_id, station_id, attempt_id):
    station = Station.query.get_or_404(station_id)
    videos = StationVideo.query.filter_by(station_id=station_id).order_by(StationVideo.video_order).all()
    resources = StationResource.query.filter_by(station_id=station_id).all()
    interactions = StationInteraction.query.filter_by(station_id=station_id).order_by(StationInteraction.interaction_order).all()
    
    # Check if station attempt exists, create if not
    station_attempt = StationAttempt.query.filter_by(
        exam_attempt_id=attempt_id,
        station_id=station_id
    ).first()
    
    if not station_attempt:
        station_attempt = StationAttempt(
            exam_attempt_id=attempt_id,
            station_id=station_id,
            max_score=50.0  # This would be calculated based on PEP criteria
        )
        db.session.add(station_attempt)
        db.session.commit()
    
    return render_template('station.html', 
                         station=station, 
                         videos=videos, 
                         resources=resources, 
                         interactions=interactions,
                         station_attempt=station_attempt,
                         attempt_id=attempt_id)

@app.route('/submit_response', methods=['POST'])
@login_required
def submit_response():
    data = request.get_json()
    station_attempt_id = data.get('station_attempt_id')
    interaction_id = data.get('interaction_id')
    response_data = data.get('response_data')
    response_time = data.get('response_time', 0)
    
    # Save response
    response = InteractionResponse(
        station_attempt_id=station_attempt_id,
        interaction_id=interaction_id,
        response_data=str(response_data),
        response_time_seconds=response_time
    )
    
    db.session.add(response)
    db.session.commit()
    
    return jsonify({'success': True, 'response_id': response.id})

@app.route('/complete_station/<int:station_attempt_id>')
@login_required
def complete_station(station_attempt_id):
    station_attempt = StationAttempt.query.get_or_404(station_attempt_id)
    station_attempt.completed_at = datetime.utcnow()
    station_attempt.status = 'completed'
    
    # Calculate score (simplified - would be based on PEP criteria)
    station_attempt.score = 25.0  # Placeholder score
    
    db.session.commit()
    
    # Get next station or complete exam
    current_station = station_attempt.station
    next_station = Station.query.filter(
        Station.exam_id == current_station.exam_id,
        Station.station_order > current_station.station_order
    ).order_by(Station.station_order).first()
    
    if next_station:
        return redirect(url_for('station_view', 
                              exam_id=current_station.exam_id, 
                              station_id=next_station.id, 
                              attempt_id=station_attempt.exam_attempt_id))
    else:
        # Complete exam
        exam_attempt = station_attempt.exam_attempt
        exam_attempt.completed_at = datetime.utcnow()
        exam_attempt.status = 'completed'
        exam_attempt.total_score = 50.0  # Placeholder total score
        db.session.commit()
        
        return redirect(url_for('exam_results', attempt_id=exam_attempt.id))

@app.route('/results/<int:attempt_id>')
@login_required
def exam_results(attempt_id):
    attempt = ExamAttempt.query.get_or_404(attempt_id)
    return render_template('results.html', attempt=attempt)

# Admin/Evaluator routes
@app.route('/admin')
@login_required
def admin():
    if current_user.user_type != 'evaluator':
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    exams = Exam.query.all()
    return render_template('admin/dashboard.html', exams=exams)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=8080)