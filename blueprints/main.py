from flask import Blueprint, render_template, request
from flask_login import login_required, current_user

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Main landing page"""
    return render_template('index.html')

@main_bp.route('/login')
def login_page():
    """Login page"""
    return render_template('login.html')

@main_bp.route('/register')
def register_page():
    """Registration page"""
    return render_template('register.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    # TODO: Implement dashboard template in Task 7
    return render_template('dashboard.html', user=current_user)

@main_bp.route('/compose')
@login_required
def compose():
    """Message composition page"""
    # TODO: Implement compose template in Task 7
    return render_template('compose.html')

@main_bp.route('/inbox')
@login_required
def inbox():
    """Message inbox page"""
    # TODO: Implement inbox template in Task 7
    return render_template('inbox.html')