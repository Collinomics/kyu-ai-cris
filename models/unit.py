from database import db

class CourseUnit(db.Model):
    __tablename__ = 'course_units'
    
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    unit_code = db.Column(db.String(50), nullable=False)
    unit_name = db.Column(db.String(200), nullable=False)
    credits = db.Column(db.Integer, nullable=False)
    
    def __repr__(self):
        return f'<CourseUnit {self.unit_code}>'