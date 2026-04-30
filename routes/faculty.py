from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import faculty_admin_required

faculty_bp = Blueprint('faculty', __name__)

@faculty_bp.route('/dashboard')
@login_required
@faculty_admin_required
def dashboard():
    context = {
        'active_page': 'dashboard',
        'role_dashboard': 'faculty.dashboard',
        'stats': {
            'my_courses': 24,
            'pending_submission': 3,
            'approved_courses': 12,
            'published_courses': 9
        },
        'recent_activity': [
            {'date': '15-Apr', 'activity': 'BSc IT - Submitted for approval', 'status': 'pending'},
            {'date': '14-Apr', 'activity': 'Diploma in CS - Updated course units', 'status': 'saved'},
            {'date': '12-Apr', 'activity': 'BSc SE - Returned by Registrar', 'status': 'rejected'},
        ]
    }
    return render_template('admin/faculty_dashboard.html', **context)