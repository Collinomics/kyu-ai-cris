from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, IntegerField, BooleanField
from wtforms.validators import DataRequired, Optional

class CourseForm(FlaskForm):
    # Basic Information
    title = StringField('Course Title', validators=[DataRequired()])
    code = StringField('Course Code', validators=[DataRequired()])
    program_level = SelectField('Program Level', choices=[
        ('Diploma', 'Diploma'),
        ('Degree', 'Degree'),
        ('Postgraduate', 'Postgraduate')
    ], validators=[DataRequired()])
    duration = IntegerField('Duration', validators=[DataRequired()])
    duration_unit = SelectField('Unit', choices=[('Years', 'Years'), ('Semesters', 'Semesters')])
    faculty = StringField('School/Faculty', validators=[DataRequired()])
    department = StringField('Department', validators=[DataRequired()])
    campus = StringField('Campus', default='Main Campus')
    
    # Descriptions
    description = TextAreaField('Course Description', validators=[DataRequired()])
    career_prospects = TextAreaField('Career Prospects', validators=[DataRequired()])
    
    # Entry Requirements
    olevel_min = StringField('O-Level Minimum', validators=[DataRequired()])
    alevel_reqs = StringField('A-Level Requirements')
    special_requirements = TextAreaField('Special Requirements')
    
    # Flags
    requires_interview = BooleanField('Requires Interview')
    requires_portfolio = BooleanField('Requires Portfolio')
    mature_entry = BooleanField('Mature Entry Available')
    
    # Internship
    has_internship = BooleanField('Has Internship')
    internship_duration = StringField('Internship Duration')
    internship_period = StringField('Internship Period')