from flask import Flask, redirect, url_for
from flask_login import LoginManager, current_user
from dotenv import load_dotenv
import os
from routes.units import units_bp

load_dotenv()

# Initialize extensions
from database import db
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kyu_courses.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions with app
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please login to access this page.'
    
    # Import models after db is initialized
    from models.user import User
    from models.course import Course
    from models.unit import CourseUnit
    from models.application import StudentApplication
    from models.cycle import ApplicationCycle
    
    # User loader for Flask-Login
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Import and register blueprints
    from routes.auth import auth_bp
    from routes.faculty import faculty_bp
    from routes.hod import hod_bp
    from routes.dean import dean_bp
    from routes.registrar import registrar_bp
    from routes.admissions import admissions_bp
    from routes.dean_students import dean_students_bp
    from routes.courses import courses_bp
    from routes.applications import applications_bp
    from routes.reports import reports_bp
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(faculty_bp, url_prefix='/faculty')
    app.register_blueprint(hod_bp, url_prefix='/hod')
    app.register_blueprint(dean_bp, url_prefix='/dean')
    app.register_blueprint(registrar_bp, url_prefix='/registrar')
    app.register_blueprint(admissions_bp, url_prefix='/admissions')
    app.register_blueprint(dean_students_bp, url_prefix='/dean-students')
    app.register_blueprint(courses_bp, url_prefix='/courses')
    app.register_blueprint(applications_bp, url_prefix='/applications')
    app.register_blueprint(reports_bp, url_prefix='/reports')
    app.register_blueprint(units_bp, url_prefix='/units')
    
    # Home route - redirect based on role
    @app.route('/')
    def index():
        if current_user.is_authenticated:
            role_dashboards = {
                'faculty_admin': 'faculty.dashboard',
                'hod': 'hod.dashboard',
                'dean': 'dean.dashboard',
                'registrar': 'registrar.dashboard',
                'admissions': 'admissions.dashboard',
                'dean_students': 'dean_students.dashboard'
            }
            return redirect(url_for(role_dashboards.get(current_user.role, 'auth.login')))
        return redirect(url_for('auth.login'))
    
    return app

# Create the app instance
app = create_app()

if __name__ == '__main__':
    app.run(debug=True)