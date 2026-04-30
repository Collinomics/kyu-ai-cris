from flask import Blueprint, render_template
from flask_login import login_required, current_user

reports_bp = Blueprint('reports', __name__)

@reports_bp.route('/')
@login_required
def index():
    context = {
        'active_page': 'reports'
    }
    return render_template('admin/reports.html', **context)