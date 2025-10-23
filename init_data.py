from app import app, db, User, Exam, Station, StationVideo, StationResource, StationInteraction, InteractionOption, PEPCriteria
from werkzeug.security import generate_password_hash

def init_database():
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Check if data already exists
        if User.query.first():
            print("Database already initialized!")
            return
        
        # Create sample users
        student = User(
            username='student',
            email='student@vosce.com',
            password_hash=generate_password_hash('password'),
            full_name='John Smith',
            user_type='student'
        )
        
        evaluator = User(
            username='evaluator',
            email='evaluator@vosce.com',
            password_hash=generate_password_hash('admin123'),
            full_name='Dr. Sarah Johnson',
            user_type='evaluator'
        )
        
        db.session.add(student)
        db.session.add(evaluator)
        db.session.commit()
        
        # Create sample exam
        exam = Exam(
            title='Clinical Skills Assessment - Internal Medicine',
            description='A comprehensive examination of clinical skills in internal medicine focusing on patient assessment, diagnostic reasoning, and management planning.',
            duration_minutes=30,
            is_active=True
        )
        
        db.session.add(exam)
        db.session.commit()
        
        # Create Station 1: Chest Pain Assessment
        station1 = Station(
            exam_id=exam.id,
            title='Chest Pain Assessment',
            description='Evaluate and manage a patient presenting with acute chest pain',
            case_summary='A 55-year-old male presents to the emergency department with sudden onset of central chest pain radiating to the left arm and jaw. He has a history of hypertension and is a smoker. The pain started 2 hours ago while at rest.',
            patient_profile='55-year-old male, construction worker, history of hypertension, smoker (20 pack-years), no known cardiac disease',
            clinical_condition='Acute coronary syndrome - suspected myocardial infarction',
            duration_minutes=15,
            station_order=1
        )
        
        db.session.add(station1)
        db.session.commit()
        
        # Add videos for Station 1
        video1 = StationVideo(
            station_id=station1.id,
            title='Introduction - Case Presentation',
            video_path='static/videos/station1_intro.mp4',
            video_order=1,
            duration_seconds=120
        )
        
        video2 = StationVideo(
            station_id=station1.id,
            title='Patient Interview - History Taking',
            video_path='static/videos/station1_patient.mp4',
            video_order=2,
            duration_seconds=180
        )
        
        db.session.add(video1)
        db.session.add(video2)
        db.session.commit()
        
        # Add resources for Station 1
        resource1 = StationResource(
            station_id=station1.id,
            title='Initial ECG Results',
            resource_type='medical_report',
            file_path='static/resources/station1_ecg.pdf'
        )
        
        resource2 = StationResource(
            station_id=station1.id,
            title='Laboratory Results',
            resource_type='lab_result',
            file_path='static/resources/station1_labs.pdf'
        )
        
        resource3 = StationResource(
            station_id=station1.id,
            title='Chest Pain Protocol',
            resource_type='infographic',
            file_path='static/resources/station1_protocol.png'
        )
        
        db.session.add(resource1)
        db.session.add(resource2)
        db.session.add(resource3)
        db.session.commit()
        
        # Add interactions for Station 1
        interaction1 = StationInteraction(
            station_id=station1.id,
            interaction_type='video_response',
            prompt_text='Please provide your initial assessment and differential diagnoses for this patient with chest pain.',
            max_response_time=180,
            interaction_order=1
        )
        
        interaction2 = StationInteraction(
            station_id=station1.id,
            interaction_type='multiple_choice',
            prompt_text='Based on the ECG results, what is the most likely diagnosis?',
            max_response_time=60,
            interaction_order=2
        )
        
        interaction3 = StationInteraction(
            station_id=station1.id,
            interaction_type='text_response',
            prompt_text='Outline your immediate management plan and medication orders for this patient.',
            max_response_time=300,
            interaction_order=3
        )
        
        db.session.add(interaction1)
        db.session.add(interaction2)
        db.session.add(interaction3)
        db.session.commit()
        
        # Add options for multiple choice interaction
        option1 = InteractionOption(
            interaction_id=interaction2.id,
            option_text='ST-elevation myocardial infarction (STEMI) in the anterior leads',
            is_correct=True,
            points_value=10
        )
        
        option2 = InteractionOption(
            interaction_id=interaction2.id,
            option_text='Non-ST-elevation myocardial infarction (NSTEMI)',
            is_correct=False,
            points_value=0
        )
        
        option3 = InteractionOption(
            interaction_id=interaction2.id,
            option_text='Unstable angina',
            is_correct=False,
            points_value=0
        )
        
        option4 = InteractionOption(
            interaction_id=interaction2.id,
            option_text='Pulmonary embolism',
            is_correct=False,
            points_value=0
        )
        
        db.session.add(option1)
        db.session.add(option2)
        db.session.add(option3)
        db.session.add(option4)
        db.session.commit()
        
        # Add PEP criteria for Station 1
        pep1 = PEPCriteria(
            station_id=station1.id,
            criterion_name='History Taking',
            description='Systematic collection of relevant history including onset, duration, radiation, associated symptoms',
            weight_factor=1.5,
            max_points=15
        )
        
        pep2 = PEPCriteria(
            station_id=station1.id,
            criterion_name='Differential Diagnosis',
            description='Generation of appropriate differential diagnoses with prioritization',
            weight_factor=2.0,
            max_points=20
        )
        
        pep3 = PEPCriteria(
            station_id=station1.id,
            criterion_name='ECG Interpretation',
            description='Accurate interpretation of ECG findings',
            weight_factor=1.8,
            max_points=18
        )
        
        pep4 = PEPCriteria(
            station_id=station1.id,
            criterion_name='Management Plan',
            description='Appropriate immediate management and medication selection',
            weight_factor=2.2,
            max_points=22
        )
        
        pep5 = PEPCriteria(
            station_id=station1.id,
            criterion_name='Communication Skills',
            description='Clear, professional communication and patient education',
            weight_factor=1.5,
            max_points=15
        )
        
        db.session.add(pep1)
        db.session.add(pep2)
        db.session.add(pep3)
        db.session.add(pep4)
        db.session.add(pep5)
        db.session.commit()
        
        # Create Station 2: Abdominal Pain
        station2 = Station(
            exam_id=exam.id,
            title='Abdominal Pain Assessment',
            description='Evaluate and manage a patient presenting with acute abdominal pain',
            case_summary='A 28-year-old female presents with sudden onset of right lower quadrant abdominal pain that started 6 hours ago. The pain is sharp, constant, and associated with nausea. She has no significant past medical history.',
            patient_profile='28-year-old female, teacher, no past surgical history, regular menstrual cycles, last menstrual period 2 weeks ago',
            clinical_condition='Acute appendicitis - suspected',
            duration_minutes=15,
            station_order=2
        )
        
        db.session.add(station2)
        db.session.commit()
        
        # Add videos for Station 2
        video3 = StationVideo(
            station_id=station2.id,
            title='Introduction - Abdominal Pain Case',
            video_path='static/videos/station2_intro.mp4',
            video_order=1,
            duration_seconds=90
        )
        
        video4 = StationVideo(
            station_id=station2.id,
            title='Physical Examination',
            video_path='static/videos/station2_exam.mp4',
            video_order=2,
            duration_seconds=240
        )
        
        db.session.add(video3)
        db.session.add(video4)
        db.session.commit()
        
        # Add resources for Station 2
        resource4 = StationResource(
            station_id=station2.id,
            title='Complete Blood Count',
            resource_type='lab_result',
            file_path='static/resources/station2_cbc.pdf'
        )
        
        resource5 = StationResource(
            station_id=station2.id,
            title='CT Scan Report',
            resource_type='medical_report',
            file_path='static/resources/station2_ct.pdf'
        )
        
        db.session.add(resource4)
        db.session.add(resource5)
        db.session.commit()
        
        # Add interactions for Station 2
        interaction4 = StationInteraction(
            station_id=station2.id,
            interaction_type='audio_response',
            prompt_text='Describe your approach to examining this patient with right lower quadrant pain.',
            max_response_time=120,
            interaction_order=1
        )
        
        interaction5 = StationInteraction(
            station_id=station2.id,
            interaction_type='multiple_choice',
            prompt_text='Based on the clinical presentation and lab results, what is the most likely diagnosis?',
            max_response_time=60,
            interaction_order=2
        )
        
        interaction6 = StationInteraction(
            station_id=station2.id,
            interaction_type='text_response',
            prompt_text='Write a brief progress note including your assessment, plan, and any consultations needed.',
            max_response_time=240,
            interaction_order=3
        )
        
        db.session.add(interaction4)
        db.session.add(interaction5)
        db.session.add(interaction6)
        db.session.commit()
        
        # Add options for multiple choice interaction (Station 2)
        option5 = InteractionOption(
            interaction_id=interaction5.id,
            option_text='Acute appendicitis',
            is_correct=True,
            points_value=10
        )
        
        option6 = InteractionOption(
            interaction_id=interaction5.id,
            option_text='Ovarian torsion',
            is_correct=False,
            points_value=0
        )
        
        option7 = InteractionOption(
            interaction_id=interaction5.id,
            option_text='Pelvic inflammatory disease',
            is_correct=False,
            points_value=0
        )
        
        option8 = InteractionOption(
            interaction_id=interaction5.id,
            option_text='Kidney stone',
            is_correct=False,
            points_value=0
        )
        
        db.session.add(option5)
        db.session.add(option6)
        db.session.add(option7)
        db.session.add(option8)
        db.session.commit()
        
        # Add PEP criteria for Station 2
        pep6 = PEPCriteria(
            station_id=station2.id,
            criterion_name='Examination Skills',
            description='Systematic abdominal examination technique',
            weight_factor=1.8,
            max_points=18
        )
        
        pep7 = PEPCriteria(
            station_id=station2.id,
            criterion_name='Diagnostic Reasoning',
            description='Clinical reasoning and diagnosis formulation',
            weight_factor=2.0,
            max_points=20
        )
        
        pep8 = PEPCriteria(
            station_id=station2.id,
            criterion_name='Test Interpretation',
            description='Interpretation of laboratory and imaging studies',
            weight_factor=1.7,
            max_points=17
        )
        
        pep9 = PEPCriteria(
            station_id=station2.id,
            criterion_name='Management Planning',
            description='Appropriate management and follow-up planning',
            weight_factor=2.0,
            max_points=20
        )
        
        pep10 = PEPCriteria(
            station_id=station2.id,
            criterion_name='Documentation',
            description='Clear and concise medical documentation',
            weight_factor=1.5,
            max_points=15
        )
        
        db.session.add(pep6)
        db.session.add(pep7)
        db.session.add(pep8)
        db.session.add(pep9)
        db.session.add(pep10)
        db.session.commit()
        
        print("Database initialized successfully!")
        print("Sample users created:")
        print("  - Username: student, Password: password")
        print("  - Username: evaluator, Password: admin123")

if __name__ == '__main__':
    init_database()