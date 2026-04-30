from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import admissions_required

applications_bp = Blueprint('applications', __name__)

@applications_bp.route('/')
@login_required
@admissions_required
def index():
    context = {
        'active_page': 'applications',
        'role_dashboard': 'admissions.dashboard'
    }
    return render_template('admin/applications.html', **context)