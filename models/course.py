from database import db

class Course(db.Model):
    __tablename__ = 'courses'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    code = db.Column(db.String(50), unique=True, nullable=False)
    program_level = db.Column(db.String(50), nullable=False)
    duration = db.Column(db.Integer, nullable=False)
    duration_unit = db.Column(db.String(20), nullable=False)
    faculty = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    campus = db.Column(db.String(100), default='Main Campus')
    description = db.Column(db.Text, nullable=False)
    career_prospects = db.Column(db.Text, nullable=False)
    olevel_min = db.Column(db.String(200), nullable=False)
    alevel_reqs = db.Column(db.String(200))
    special_requirements = db.Column(db.Text)
    requires_interview = db.Column(db.Boolean, default=False)
    requires_portfolio = db.Column(db.Boolean, default=False)
    mature_entry = db.Column(db.Boolean, default=False)
    has_internship = db.Column(db.Boolean, default=False)
    internship_duration = db.Column(db.String(50))
    internship_period = db.Column(db.String(100))
    status = db.Column(db.String(50), default='draft')
    created_by = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    
    def __repr__(self):
        return f'<Course {self.code}>'