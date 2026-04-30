from database import db

class StudentApplication(db.Model):
    __tablename__ = 'student_applications'
    
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(150), nullable=False)
    student_email = db.Column(db.String(120), nullable=False)
    student_phone = db.Column(db.String(20))
    qualification = db.Column(db.String(100))
    course_id = db.Column(db.Integer, nullable=True)
    cycle_id = db.Column(db.Integer, nullable=True)
    application_date = db.Column(db.DateTime, default=db.func.current_timestamp())
    status = db.Column(db.String(50), default='pending')
    notes = db.Column(db.Text)
    
    def __repr__(self):
        return f'<Application {self.student_name}>'