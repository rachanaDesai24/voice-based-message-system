from flask import Blueprint, request, jsonify, session
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from models import User, UserSession
from extensions import db
import re

auth_bp = Blueprint('auth', __name__)

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    if not re.search(r'[A-Za-z]', password):
        return False, "Password must contain at least one letter"
    if not re.search(r'\d', password):
        return False, "Password must contain at least one number"
    return True, "Password is valid"

@auth_bp.route('/register', methods=['POST'])
def register():
    """User registration endpoint"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': {
                    'code': 'INVALID_REQUEST',
                    'message': 'Request must contain JSON data',
                    'suggestions': ['Ensure Content-Type is application/json']
                }
            }), 400
        
        username = data.get('username', '').strip()
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        
        # Validate required fields
        if not username or not email or not password:
            return jsonify({
                'error': {
                    'code': 'MISSING_FIELDS',
                    'message': 'Username, email, and password are required',
                    'suggestions': ['Provide all required fields']
                }
            }), 400
        
        # Validate username
        if len(username) < 3 or len(username) > 80:
            return jsonify({
                'error': {
                    'code': 'INVALID_USERNAME',
                    'message': 'Username must be between 3 and 80 characters',
                    'suggestions': ['Choose a username between 3 and 80 characters']
                }
            }), 400
        
        # Validate email
        if not validate_email(email):
            return jsonify({
                'error': {
                    'code': 'INVALID_EMAIL',
                    'message': 'Please provide a valid email address',
                    'suggestions': ['Use format: user@example.com']
                }
            }), 400
        
        # Validate password
        is_valid, message = validate_password(password)
        if not is_valid:
            return jsonify({
                'error': {
                    'code': 'INVALID_PASSWORD',
                    'message': message,
                    'suggestions': ['Use at least 8 characters with letters and numbers']
                }
            }), 400
        
        # Check if user already exists
        existing_user = User.query.filter(
            (User.username == username) | (User.email == email)
        ).first()
        
        if existing_user:
            if existing_user.username == username:
                return jsonify({
                    'error': {
                        'code': 'USERNAME_EXISTS',
                        'message': 'Username already exists',
                        'suggestions': ['Choose a different username']
                    }
                }), 409
            else:
                return jsonify({
                    'error': {
                        'code': 'EMAIL_EXISTS',
                        'message': 'Email already registered',
                        'suggestions': ['Use a different email or try logging in']
                    }
                }), 409
        
        # Create new user
        user = User(username, email, password)
        db.session.add(user)
        db.session.commit()
        
        return jsonify({
            'message': 'User registered successfully',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'error': {
                'code': 'REGISTRATION_FAILED',
                'message': 'Registration failed due to server error',
                'suggestions': ['Please try again later']
            }
        }), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': {
                    'code': 'INVALID_REQUEST',
                    'message': 'Request must contain JSON data',
                    'suggestions': ['Ensure Content-Type is application/json']
                }
            }), 400
        
        username_or_email = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username_or_email or not password:
            return jsonify({
                'error': {
                    'code': 'MISSING_CREDENTIALS',
                    'message': 'Username/email and password are required',
                    'suggestions': ['Provide both username/email and password']
                }
            }), 400
        
        # Find user by username or email
        user = User.query.filter(
            (User.username == username_or_email) | (User.email == username_or_email.lower())
        ).first()
        
        if not user or not user.check_password(password):
            return jsonify({
                'error': {
                    'code': 'INVALID_CREDENTIALS',
                    'message': 'Invalid username/email or password',
                    'suggestions': ['Check your credentials and try again']
                }
            }), 401
        
        if not user.is_active:
            return jsonify({
                'error': {
                    'code': 'ACCOUNT_DISABLED',
                    'message': 'Your account has been disabled',
                    'suggestions': ['Contact support for assistance']
                }
            }), 403
        
        # Log in user
        login_user(user, remember=True)
        user.update_last_login()
        
        # Create user session
        user_session = UserSession(user.id)
        db.session.add(user_session)
        db.session.commit()
        
        return jsonify({
            'message': 'Login successful',
            'user': user.to_dict(),
            'session_token': user_session.session_token
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': {
                'code': 'LOGIN_FAILED',
                'message': 'Login failed due to server error',
                'suggestions': ['Please try again later']
            }
        }), 500

@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    """User logout endpoint"""
    try:
        # Get session token from request
        session_token = request.headers.get('Authorization', '').replace('Bearer ', '')
        
        # Deactivate user session if token provided
        if session_token:
            user_session = UserSession.query.filter_by(
                session_token=session_token,
                user_id=current_user.id
            ).first()
            if user_session:
                user_session.deactivate()
        
        # Log out user
        logout_user()
        
        return jsonify({
            'message': 'Logout successful'
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': {
                'code': 'LOGOUT_FAILED',
                'message': 'Logout failed due to server error',
                'suggestions': ['Please try again']
            }
        }), 500

@auth_bp.route('/profile', methods=['GET'])
@login_required
def get_profile():
    """Get current user profile"""
    try:
        return jsonify({
            'user': current_user.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            'error': {
                'code': 'PROFILE_FETCH_FAILED',
                'message': 'Failed to fetch user profile',
                'suggestions': ['Please try again']
            }
        }), 500

@auth_bp.route('/change-password', methods=['POST'])
@login_required
def change_password():
    """Change user password"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': {
                    'code': 'INVALID_REQUEST',
                    'message': 'Request must contain JSON data',
                    'suggestions': ['Ensure Content-Type is application/json']
                }
            }), 400
        
        current_password = data.get('current_password', '')
        new_password = data.get('new_password', '')
        
        if not current_password or not new_password:
            return jsonify({
                'error': {
                    'code': 'MISSING_PASSWORDS',
                    'message': 'Current and new passwords are required',
                    'suggestions': ['Provide both current and new passwords']
                }
            }), 400
        
        # Verify current password
        if not current_user.check_password(current_password):
            return jsonify({
                'error': {
                    'code': 'INVALID_CURRENT_PASSWORD',
                    'message': 'Current password is incorrect',
                    'suggestions': ['Enter your correct current password']
                }
            }), 401
        
        # Validate new password
        is_valid, message = validate_password(new_password)
        if not is_valid:
            return jsonify({
                'error': {
                    'code': 'INVALID_NEW_PASSWORD',
                    'message': message,
                    'suggestions': ['Use at least 8 characters with letters and numbers']
                }
            }), 400
        
        # Update password
        current_user.set_password(new_password)
        db.session.commit()
        
        return jsonify({
            'message': 'Password changed successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'error': {
                'code': 'PASSWORD_CHANGE_FAILED',
                'message': 'Password change failed due to server error',
                'suggestions': ['Please try again later']
            }
        }), 500