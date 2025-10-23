# vOSCE Medical Examination Platform

A comprehensive Virtual Objective Structured Clinical Examination (vOSCE) platform designed for medical students to practice and demonstrate clinical skills in simulated environments.

## Features

### 🎯 Core Functionality
- **Complete Examination System**: Two 15-minute stations totaling 30 minutes
- **Multi-format Interactions**: Video, audio, text, and multiple-choice responses
- **Digital Resources**: Lab results, medical reports, infographics, and protocols
- **PEP Evaluation**: Expected Procedure Pattern scoring system
- **Real-time Performance Tracking**: Timer, progress monitoring, and instant feedback

### 🏥 Clinical Scenarios
- **Station 1**: Chest Pain Assessment (Cardiology)
- **Station 2**: Abdominal Pain Assessment (General Surgery)

### 👥 User Management
- **Student Accounts**: Secure login, exam attempts, and result tracking
- **Evaluator Accounts**: Administrative access and performance analysis
- **Role-based Authentication**: Secure user access control

### 📊 Performance Analytics
- **Detailed Scoring**: PEP criteria-based evaluation
- **Progress Reports**: Time analysis, competency metrics
- **Grade Classification**: Excellent, Very Good, Good, Satisfactory, Needs Improvement

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLAlchemy with SQLite
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Authentication**: Flask-Login with password hashing
- **File Storage**: Local file system with organized directory structure

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Setup Instructions

1. **Clone and Navigate**
   ```bash
   cd vosceapp
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize Database**
   ```bash
   python init_data.py
   ```

4. **Run Application**
   ```bash
   python app.py
   ```

5. **Access Platform**
   - Open browser to `http://localhost:8080`
   - Use demo credentials below

## Demo Credentials

### Student Account
- **Username**: `student`
- **Password**: `password`

### Evaluator Account
- **Username**: `evaluator`
- **Password**: `admin123`

## Project Structure

```
vosceapp/
├── app.py                    # Main Flask application
├── init_data.py             # Database initialization script
├── requirements.txt         # Python dependencies
├── templates/               # HTML templates
│   ├── base.html           # Base template with navigation
│   ├── index.html          # Landing page
│   ├── login.html          # Login page
│   ├── register.html       # Registration page
│   ├── dashboard.html      # Student dashboard
│   ├── exam_detail.html    # Examination details
│   ├── station.html        # Station interface
│   └── results.html        # Performance results
├── static/                 # Static assets
│   └── uploads/           # File upload directory
└── README.md              # This file
```

## Database Schema

### Core Models
- **User**: Student and evaluator accounts
- **Exam**: Examination definitions and metadata
- **Station**: Individual examination stations
- **StationVideo**: Video segments for simulations
- **StationResource**: Digital medical resources
- **StationInteraction**: Response prompts and interfaces
- **PEPCriteria**: Evaluation criteria and scoring
- **ExamAttempt**: User examination sessions
- **StationAttempt**: Individual station attempts
- **InteractionResponse**: User response data

## Examination Flow

1. **Authentication**: Student logs into platform
2. **Dashboard**: View available examinations
3. **Exam Start**: Begin examination session
4. **Station Navigation**: 
   - Introduction video with virtual instructor
   - Clinical scenario presentation
   - Video-based patient interactions
   - Resource access (labs, reports, protocols)
   - Multi-format response collection
5. **Completion**: Automatic scoring and report generation

## Response Types

### Video Response
- Recording interface with timer
- Professional communication assessment

### Audio Response  
- Voice recording capability
- Verbal reasoning evaluation

### Text Response
- Rich text input fields
- Documentation skills assessment

### Multiple Choice
- Single-select questions
- Clinical decision-making evaluation

## Digital Resources

- **Laboratory Results**: Blood work, imaging studies
- **Medical Reports**: Radiology, pathology, consultations
- **Infographics**: Clinical protocols, algorithms
- **Reference Documents**: Guidelines, treatment protocols

## Evaluation System (PEP)

### Scoring Criteria
- Clinical knowledge and reasoning
- Communication skills
- Time management
- Decision-making process
- Professional conduct
- Documentation quality

### Weight Factors
- Each criterion has configurable weighting
- Maximum points allocated per station
- Automated score calculation

## Security Features

- Password hashing with Werkzeug
- Session-based authentication
- Role-based access control
- Input validation and sanitization
- SQL injection protection

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge

## Mobile Responsiveness

- Responsive design for tablets and mobile devices
- Touch-friendly interface
- Adaptive layouts

## Future Enhancements

- Video recording functionality
- Real-time collaboration features
- Advanced analytics dashboard
- Integration with LMS systems
- AI-powered feedback generation
- Multi-language support

## Support

For technical support or questions about the platform, please contact the development team.



## .gitignore and why it matters

A `.gitignore` file tells Git which files and directories to ignore. This repository includes a recommended `.gitignore` that excludes:

- Python bytecode and caches (e.g. `__pycache__`)
- Virtual environment directories (`.venv`, `venv`)
- Local SQLite databases and `instance/`
- Uploaded files under `static/uploads/`
- Environment files like `.env` which may contain secrets
- IDE/editor folders like `.vscode/` and `.idea/`

Keeping these out of version control prevents accidental commits of secrets, large binaries, or machine-specific files.

## Quick start script (macOS / zsh)

A helper script `start_server.sh` is provided to simplify local setup. It will:

1. Create or reuse a Python virtual environment in `.venv`
2. Install dependencies from `requirements.txt`
3. Run `init_data.py` if present to initialize the database
4. Start `app.py` in the background and open `http://localhost:8080`

Usage (from the project root, macOS zsh):

```bash
chmod +x start_server.sh
./start_server.sh
```

Notes:

- The script uses `python3` to create the venv. Ensure `python3` is available in your PATH.
- Server logs are written to `server.log` in the project root.
- If you prefer to run the server in the foreground for debugging, run `python app.py` directly.
