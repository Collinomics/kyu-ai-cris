from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import registrar_required

registrar_bp = Blueprint('registrar', __name__)

@registrar_bp.route('/dashboard')
@login_required
@registrar_required
def dashboard():
    context = {
        'active_page': 'dashboard',
        'role_dashboard': 'registrar.dashboard',
        'stats': {
            'total_courses': 124,
            'pending_registrar_approval': 7,
            'published_courses': 98,
            'active_programmes': 32
        },
        'pending_courses': [
            {'title': 'BSc AI', 'faculty': 'Computing & IT', 'dean_approved_date': '15-Apr'},
            {'title': 'MBA', 'faculty': 'Business', 'dean_approved_date': '14-Apr'},
            {'title': 'BSc Nursing', 'faculty': 'Health Sciences', 'dean_approved_date': '13-Apr'},
        ],
        'ai_health': {
            'last_sync': '2 minutes ago',
            'status': 'healthy',
            'openai_status': 'available',
            'cost_month': 85000,
            'satisfaction_rate': 87
        }
    }
    return render_template('admin/registrar_dashboard.html', **context)