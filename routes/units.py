from flask import Blueprint, render_template, request, flash, redirect, url_for, jsonify
from flask_login import login_required, current_user
from database import db
from models.course import Course
from models.unit import CourseUnit
from utils.decorators import role_required

units_bp = Blueprint('units', __name__)

@units_bp.route('/')
@login_required
@role_required('faculty_admin', 'hod', 'dean', 'registrar')
def index():
    """Show course units page with course selector"""
    # Get courses based on user role
    if current_user.role == 'faculty_admin':
        courses = Course.query.filter_by(faculty=current_user.faculty).all()
    elif current_user.role == 'hod':
        courses = Course.query.filter_by(department=current_user.department).all()
    elif current_user.role == 'dean':
        courses = Course.query.filter_by(faculty=current_user.faculty).all()
    else:
        courses = Course.query.all()
    
    return render_template('admin/course_units.html', 
                         courses=courses,
                         selected_course=None,
                         units=[],
                         active_page='units')

@units_bp.route('/get_units/<int:course_id>')
@login_required
def get_units(course_id):
    """Get units for a specific course (AJAX)"""
    units = CourseUnit.query.filter_by(course_id=course_id).order_by(CourseUnit.semester, CourseUnit.unit_code).all()
    
    # Group units by semester
    units_by_semester = {}
    for unit in units:
        if unit.semester not in units_by_semester:
            units_by_semester[unit.semester] = []
        units_by_semester[unit.semester].append(unit)
    
    return jsonify({
        'units_by_semester': [
            {
                'semester': semester,
                'units': [
                    {
                        'id': u.id,
                        'unit_code': u.unit_code,
                        'unit_name': u.unit_name,
                        'credits': u.credits
                    } for u in unit_list
                ]
            } for semester, unit_list in sorted(units_by_semester.items())
        ]
    })

@units_bp.route('/add', methods=['POST'])
@login_required
@role_required('faculty_admin', 'registrar')
def add_unit():
    """Add a new unit to a course"""
    course_id = request.form.get('course_id')
    unit_code = request.form.get('unit_code')
    unit_name = request.form.get('unit_name')
    semester = request.form.get('semester')
    credits = request.form.get('credits')
    
    # Validate
    if not all([course_id, unit_code, unit_name, semester, credits]):
        flash('All fields are required!', 'danger')
        return redirect(url_for('units.index'))
    
    # Check if unit code already exists for this course
    existing = CourseUnit.query.filter_by(course_id=course_id, unit_code=unit_code).first()
    if existing:
        flash(f'Unit code {unit_code} already exists for this course!', 'danger')
        return redirect(url_for('units.index'))
    
    # Create new unit
    new_unit = CourseUnit(
        course_id=course_id,
        unit_code=unit_code,
        unit_name=unit_name,
        semester=int(semester),
        credits=int(credits)
    )
    
    db.session.add(new_unit)
    db.session.commit()
    
    flash(f'Unit {unit_code} added successfully!', 'success')
    return redirect(url_for('units.index'))

@units_bp.route('/edit/<int:unit_id>', methods=['POST'])
@login_required
@role_required('faculty_admin', 'registrar')
def edit_unit(unit_id):
    """Edit an existing unit"""
    unit = CourseUnit.query.get_or_404(unit_id)
    
    unit_code = request.form.get('unit_code')
    unit_name = request.form.get('unit_name')
    semester = request.form.get('semester')
    credits = request.form.get('credits')
    
    if not all([unit_code, unit_name, semester, credits]):
        flash('All fields are required!', 'danger')
        return redirect(url_for('units.index'))
    
    unit.unit_code = unit_code
    unit.unit_name = unit_name
    unit.semester = int(semester)
    unit.credits = int(credits)
    
    db.session.commit()
    
    flash(f'Unit {unit_code} updated successfully!', 'success')
    return redirect(url_for('units.index'))

@units_bp.route('/delete/<int:unit_id>')
@login_required
@role_required('faculty_admin', 'registrar')
def delete_unit(unit_id):
    """Delete a unit"""
    unit = CourseUnit.query.get_or_404(unit_id)
    unit_code = unit.unit_code
    
    db.session.delete(unit)
    db.session.commit()
    
    flash(f'Unit {unit_code} deleted successfully!', 'success')
    return redirect(url_for('units.index'))