from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import login_required, current_user
from database import db
from models.course import Course
from models.unit import CourseUnit
from forms.course_form import CourseForm
from utils.decorators import role_required

courses_bp = Blueprint('courses', __name__)

@courses_bp.route('/')
@login_required
def list():
    # Filter based on user role
    if current_user.role == 'faculty_admin':
        courses = Course.query.filter_by(faculty=current_user.faculty).all()
    elif current_user.role == 'hod':
        courses = Course.query.filter_by(department=current_user.department).all()
    elif current_user.role == 'dean':
        courses = Course.query.filter_by(faculty=current_user.faculty).all()
    else:
        courses = Course.query.all()
    
    context = {
        'active_page': 'courses',
        'courses': courses,
        'role_dashboard': f'{current_user.role}.dashboard'
    }
    return render_template('admin/course_list.html', **context)

@courses_bp.route('/add', methods=['GET', 'POST'])
@login_required
@role_required('faculty_admin', 'registrar')
def add():
    form = CourseForm()
    
    # Pre-fill faculty/department for faculty admin
    if current_user.role == 'faculty_admin':
        form.faculty.data = current_user.faculty
        if current_user.department:
            form.department.data = current_user.department
    
    if form.validate_on_submit():
        course = Course(
            title=form.title.data,
            code=form.code.data,
            program_level=form.program_level.data,
            duration=form.duration.data,
            duration_unit=form.duration_unit.data,
            faculty=form.faculty.data,
            department=form.department.data,
            campus=form.campus.data,
            description=form.description.data,
            career_prospects=form.career_prospects.data,
            olevel_min=form.olevel_min.data,
            alevel_reqs=form.alevel_reqs.data,
            special_requirements=form.special_requirements.data,
            requires_interview=form.requires_interview.data,
            requires_portfolio=form.requires_portfolio.data,
            mature_entry=form.mature_entry.data,
            has_internship=form.has_internship.data,
            internship_duration=form.internship_duration.data,
            internship_period=form.internship_period.data,
            status='draft',
            created_by=current_user.id
        )
        db.session.add(course)
        db.session.commit()
        
        flash(f'Course {course.code} created successfully!', 'success')
        
        if request.form.get('action') == 'submit':
            course.status = 'submitted'
            db.session.commit()
            flash('Course submitted for approval.', 'info')
        
        return redirect(url_for('courses.list'))
    
    context = {
        'active_page': 'courses',
        'form': form,
        'title': 'Add New Course',
        'role_dashboard': f'{current_user.role}.dashboard'
    }
    return render_template('admin/course_form.html', **context)

@courses_bp.route('/edit/<int:course_id>', methods=['GET', 'POST'])
@login_required
def edit(course_id):
    course = Course.query.get_or_404(course_id)
    
    # Check permission
    if current_user.role == 'faculty_admin' and course.faculty != current_user.faculty:
        flash('You can only edit courses from your faculty.', 'danger')
        return redirect(url_for('courses.list'))
    
    form = CourseForm(obj=course)
    
    if form.validate_on_submit():
        form.populate_obj(course)
        course.updated_at = db.func.current_timestamp()
        db.session.commit()
        flash(f'Course {course.code} updated successfully!', 'success')
        return redirect(url_for('courses.list'))
    
    context = {
        'active_page': 'courses',
        'form': form,
        'title': f'Edit Course: {course.code}',
        'role_dashboard': f'{current_user.role}.dashboard'
    }
    return render_template('admin/course_form.html', **context)

@courses_bp.route('/pending')
@login_required
def pending():
    if current_user.role == 'hod':
        courses = Course.query.filter_by(department=current_user.department, status='submitted').all()
    elif current_user.role == 'dean':
        courses = Course.query.filter_by(faculty=current_user.faculty, status='hod_approved').all()
    elif current_user.role == 'registrar':
        courses = Course.query.filter_by(status='dean_approved').all()
    else:
        courses = Course.query.filter_by(status='submitted').all()
    
    context = {
        'active_page': 'pending',
        'courses': courses,
        'role_dashboard': f'{current_user.role}.dashboard'
    }
    return render_template('admin/course_review.html', **context)