from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import dean_required

dean_bp = Blueprint('dean', __name__)

@dean_bp.route('/dashboard')
@login_required
@dean_required
def dashboard():
    context = {
        'active_page': 'dashboard',
        'role_dashboard': 'dean.dashboard',
        'stats': {
            'pending_dean_review': 2,
            'approved_by_hod': 4,
            'sent_to_registrar': 3
        },
        'faculty_stats': {
            'total_courses': 42,
            'published': 28,
            'draft': 6,
            'under_review': 8,
            'by_department': [
                {'name': 'Computer Science', 'count': 15},
                {'name': 'Information Systems', 'count': 12},
                {'name': 'Networks & Security', 'count': 10},
                {'name': 'Software Engineering', 'count': 5},
            ]
        },
        'pending_courses': [
            {'title': 'BSc IT', 'department': 'Computer Science', 'hod_approved_date': '10-Apr'},
            {'title': 'BSc CS', 'department': 'Computer Science', 'hod_approved_date': '12-Apr'},
        ]
    }
    return render_template('admin/dean_dashboard.html', **context)