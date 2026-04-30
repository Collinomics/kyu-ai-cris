from functools import wraps
from flask import abort, flash, redirect, url_for
from flask_login import current_user

def role_required(*roles):
    """Decorator to restrict access to specific roles"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Please login to access this page.', 'warning')
                return redirect(url_for('auth.login'))
            if current_user.role not in roles:
                flash('You do not have permission to access this page.', 'danger')
                abort(403)
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def faculty_admin_required(f):
    return role_required('faculty_admin')(f)

def hod_required(f):
    return role_required('hod')(f)

def dean_required(f):
    return role_required('dean')(f)

def registrar_required(f):
    return role_required('registrar')(f)

def admissions_required(f):
    return role_required('admissions')(f)

def dean_students_required(f):
    return role_required('dean_students')(f)