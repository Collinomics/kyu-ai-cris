from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import dean_students_required

dean_students_bp = Blueprint('dean_students', __name__)

@dean_students_bp.route('/dashboard')
@login_required
@dean_students_required
def dashboard():
    context = {
        'active_page': 'dashboard',
        'role_dashboard': 'dean_students.dashboard',
        'stats': {
            'total_students': 8234,
            'applied_this_year': 2145,
            'accepted_students': 1892
        },
        'applications_by_faculty': [
            {'faculty': 'Computing & IT', 'count': 456},
            {'faculty': 'Business', 'count': 389},
            {'faculty': 'Health Sciences', 'count': 312},
            {'faculty': 'Education', 'count': 278},
            {'faculty': 'Engineering', 'count': 245},
        ],
        'recent_inquiries': [
            {'student': 'J. Mutesi', 'question': 'Accommodation for freshers?', 'date': 'Today'},
            {'student': 'P. Ochieng', 'question': 'Scholarship opportunities', 'date': 'Yesterday'},
        ]
    }
    return render_template('admin/dean_students_dashboard.html', **context)