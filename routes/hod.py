from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import hod_required

hod_bp = Blueprint('hod', __name__)

@hod_bp.route('/dashboard')
@login_required
@hod_required
def dashboard():
    context = {
        'active_page': 'dashboard',
        'role_dashboard': 'hod.dashboard',
        'stats': {
            'pending_reviews': 5,
            'approved_this_month': 8,
            'rejected_this_month': 2
        },
        'pending_courses': [
            {'title': 'BSc Cybersecurity', 'faculty_admin': 'Dr. Okello', 'submitted_date': '12-Apr'},
            {'title': 'Diploma in IT', 'faculty_admin': 'Ms. Nambi', 'submitted_date': '14-Apr'},
            {'title': 'BSc Data Science', 'faculty_admin': 'Dr. Mukasa', 'submitted_date': '15-Apr'},
        ]
    }
    return render_template('admin/hod_dashboard.html', **context)