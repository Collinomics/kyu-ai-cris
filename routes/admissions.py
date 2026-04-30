from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import admissions_required

admissions_bp = Blueprint('admissions', __name__)

@admissions_bp.route('/dashboard')
@login_required
@admissions_required
def dashboard():
    context = {
        'active_page': 'dashboard',
        'role_dashboard': 'admissions.dashboard',
        'stats': {
            'ready_to_publish': 5,
            'active_cycles': 3,
            'apps_this_week': 156,
            'pending_review': 47
        },
        'ready_courses': [
            {'title': 'BSc AI', 'approved_by': 'Registrar', 'approved_on': '16-Apr'},
            {'title': 'MSc Data Science', 'approved_by': 'Registrar', 'approved_on': '16-Apr'},
        ],
        'active_cycles': [
            {'programme': 'BSc IT', 'entry_scheme': 'Direct Entry', 'deadline': '30-May', 'applications': 127},
            {'programme': 'BSc IT', 'entry_scheme': 'Diploma Entry', 'deadline': '30-May', 'applications': 45},
            {'programme': 'BBA', 'entry_scheme': 'Direct Entry', 'deadline': '15-Jun', 'applications': 89},
        ],
        'recent_applications': [
            {'student': 'A. Okello', 'programme': 'BSc IT', 'applied_on': 'Today', 'status': 'pending'},
            {'student': 'B. Nambi', 'programme': 'BBA', 'applied_on': 'Yesterday', 'status': 'eligible'},
            {'student': 'C. Mukasa', 'programme': 'BSc CS', 'applied_on': 'Yesterday', 'status': 'not_eligible'},
        ]
    }
    return render_template('admin/admissions_dashboard.html', **context)