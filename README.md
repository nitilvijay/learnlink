# LearnLink - Academic Resource Platform

## Overview
LearnLink is a smart academic platform that helps students access, share, and manage study materials while simplifying exam preparation. The MVP focuses on resource sharing and retrieval, allowing students to view and add learning materials by semester, subject, and topic.

## Features
- **View Resources**: Filter and search academic materials by semester, subject, topic, resource type, and rating
- **Add Resources**: Upload study materials (notes, slides, videos, question papers) with categorization
- **Admin Interface**: Manage semesters, subjects, topics, and resources through Django admin

## Technology Stack
- **Backend**: Django 5.0
- **Database**: SQLite (default, can be changed to MySQL)
- **Frontend**: HTML, CSS, JavaScript (basic wireframe)

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### 2. Installation

1. Navigate to the project directory:
```bash
cd learnlink_project
```

2. Create and activate a virtual environment (recommended):
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Database Setup

1. Run migrations to create database tables:
```bash
python manage.py makemigrations
python manage.py migrate
```

2. Create a superuser for admin access:
```bash
python manage.py createsuperuser
```
Follow the prompts to set username, email, and password.

### 4. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: http://127.0.0.1:8000/

### 5. Access Admin Panel

Navigate to: http://127.0.0.1:8000/admin/

Log in with the superuser credentials created in step 3.

## Usage

### Adding Data (via Admin Panel)

1. Log in to the admin panel
2. Add Semesters (e.g., "Semester 1", "Semester 2")
3. Add Subjects under each semester (e.g., "CS101 - Data Structures")
4. Add Topics under each subject (e.g., "Arrays", "Linked Lists")
5. Add Resources under each topic (or use the frontend)

### Using the Application

1. **Home Page**: Choose to view or add resources
2. **View Resources**: 
   - Select semester, subject, and topic
   - Apply additional filters (resource type, search, sort)
   - View/download resources
3. **Add Resource**:
   - Select semester, subject, and topic
   - Enter resource details
   - Upload file or provide video URL
   - Mark as important (optional)

## Project Structure

```
learnlink_project/
├── manage.py
├── requirements.txt
├── README.md
├── learnlink/                      # Main app
│   ├── models.py                   # Database models
│   ├── views.py                    # View functions
│   ├── forms.py                    # Form definitions
│   ├── urls.py                     # URL routing
│   ├── admin.py                    # Admin configuration
│   └── templates/
│       └── learnlink/
│           ├── base.html           # Base template
│           ├── home.html           # Home page
│           ├── view_resources.html # Resource viewing
│           └── add_resource.html   # Resource upload
└── learnlink_project/              # Project settings
    ├── settings.py                 # Django settings
    ├── urls.py                     # Root URL config
    ├── wsgi.py                     # WSGI config
    └── asgi.py                     # ASGI config
```

## Models

- **Semester**: Academic semesters (e.g., Semester 1-8)
- **Subject**: Courses under each semester
- **Topic**: Topics within each subject
- **Resource**: Study materials (notes, videos, papers, etc.)

## Future Enhancements

- User authentication and profiles
- Resource rating system
- Important topic detection using analytics
- Mentorship features
- Contribution tracking
- Discussion forums
- MySQL database integration
- Advanced search and recommendations

## Notes

- This is a beginner-level MVP with basic wireframe UI
- File uploads are stored in the `media/` directory
- SQLite is used by default; change to MySQL in `settings.py` if needed
- No authentication is required for the MVP (can be added later)

## License

This project is for educational purposes.
