# setup_db.py
from app import create_app
from database import db
from werkzeug.security import generate_password_hash

def setup_database():
    app = create_app()
    
    with app.app_context():
        from models.user import User
        
        # Create tables
        db.create_all()
        print("Tables created successfully!")
        
        # Create users
        users = [
            {'username': 'faculty_admin', 'email': 'faculty@kyu.ac.ug', 'full_name': 'Dr. Faculty Admin', 'role': 'faculty_admin', 'faculty': 'Computing & IT', 'department': None},
            {'username': 'hod', 'email': 'hod@kyu.ac.ug', 'full_name': 'Prof. HOD', 'role': 'hod', 'faculty': 'Computing & IT', 'department': 'Computer Science'},
            {'username': 'dean', 'email': 'dean@kyu.ac.ug', 'full_name': 'Prof. Dean', 'role': 'dean', 'faculty': 'Computing & IT', 'department': None},
            {'username': 'registrar', 'email': 'registrar@kyu.ac.ug', 'full_name': 'Dr. Registrar', 'role': 'registrar', 'faculty': None, 'department': None},
            {'username': 'admissions', 'email': 'admissions@kyu.ac.ug', 'full_name': 'Mr. Admissions', 'role': 'admissions', 'faculty': None, 'department': None},
            {'username': 'dean_students', 'email': 'deanstudents@kyu.ac.ug', 'full_name': 'Ms. Dean Students', 'role': 'dean_students', 'faculty': None, 'department': None},
        ]
        
        for user_data in users:
            existing = User.query.filter_by(username=user_data['username']).first()
            if not existing:
                user = User(
                    username=user_data['username'],
                    email=user_data['email'],
                    password_hash=generate_password_hash('password123'),
                    full_name=user_data['full_name'],
                    role=user_data['role'],
                    faculty=user_data.get('faculty'),
                    department=user_data.get('department')
                )
                db.session.add(user)
                print(f"Added user: {user_data['username']}")
            else:
                print(f"User already exists: {user_data['username']}")
        
        db.session.commit()
        print("\n✅ Setup complete!")
        print("Passwords: password123")

if __name__ == '__main__':
    setup_database()