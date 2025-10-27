from flask import Blueprint, request, jsonify, current_app
from flask_login import login_required, current_user
from models import Message, AudioFile, MessageType
from extensions import db
from utils.auth import login_or_token_required
import os
from werkzeug.utils import secure_filename
import uuid

messages_bp = Blueprint('messages', __name__)

@messages_bp.route('/', methods=['GET'])
@login_or_token_required
def get_messages():
    """Retrieve user messages"""
    try:
        # Get query parameters
        message_type = request.args.get('type', 'all')
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 10)), 100)  # Max 100 per page
        
        # Build query
        query = Message.query.filter_by(user_id=current_user.id)
        
        if message_type != 'all':
            if message_type == 'draft':
                query = query.filter_by(message_type=MessageType.DRAFT)
            elif message_type == 'sent':
                query = query.filter_by(message_type=MessageType.SENT)
            elif message_type == 'received':
                query = query.filter_by(message_type=MessageType.RECEIVED)
        
        # Order by creation date (newest first)
        query = query.order_by(Message.created_at.desc())
        
        # Paginate
        messages = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        return jsonify({
            'messages': [message.to_dict() for message in messages.items],
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': messages.total,
                'pages': messages.pages,
                'has_next': messages.has_next,
                'has_prev': messages.has_prev
            }
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Get messages error: {e}")
        return jsonify({
            'error': {
                'code': 'FETCH_MESSAGES_FAILED',
                'message': 'Failed to retrieve messages',
                'suggestions': ['Please try again']
            }
        }), 500

@messages_bp.route('/', methods=['POST'])
@login_or_token_required
def create_message():
    """Create new message"""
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
        
        content = data.get('content', '').strip()
        recipient_email = data.get('recipient_email', '').strip()
        subject = data.get('subject', '').strip()
        
        # Create message
        message = Message(
            user_id=current_user.id,
            content=content,
            recipient_email=recipient_email,
            subject=subject
        )
        
        db.session.add(message)
        db.session.commit()
        
        return jsonify({
            'message': 'Message created successfully',
            'data': message.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Create message error: {e}")
        return jsonify({
            'error': {
                'code': 'CREATE_MESSAGE_FAILED',
                'message': 'Failed to create message',
                'suggestions': ['Please try again']
            }
        }), 500

@messages_bp.route('/<int:message_id>', methods=['GET'])
@login_or_token_required
def get_message(message_id):
    """Get specific message"""
    try:
        message = Message.query.filter_by(
            id=message_id, 
            user_id=current_user.id
        ).first()
        
        if not message:
            return jsonify({
                'error': {
                    'code': 'MESSAGE_NOT_FOUND',
                    'message': 'Message not found',
                    'suggestions': ['Check the message ID']
                }
            }), 404
        
        # Mark as read if it's a received message
        if message.message_type == MessageType.RECEIVED and not message.is_read:
            message.mark_as_read()
        
        return jsonify({
            'message': message.to_dict()
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Get message error: {e}")
        return jsonify({
            'error': {
                'code': 'FETCH_MESSAGE_FAILED',
                'message': 'Failed to retrieve message',
                'suggestions': ['Please try again']
            }
        }), 500

@messages_bp.route('/<int:message_id>', methods=['PUT'])
@login_or_token_required
def update_message(message_id):
    """Update message"""
    try:
        message = Message.query.filter_by(
            id=message_id, 
            user_id=current_user.id
        ).first()
        
        if not message:
            return jsonify({
                'error': {
                    'code': 'MESSAGE_NOT_FOUND',
                    'message': 'Message not found',
                    'suggestions': ['Check the message ID']
                }
            }), 404
        
        # Only allow editing draft messages
        if message.message_type != MessageType.DRAFT:
            return jsonify({
                'error': {
                    'code': 'MESSAGE_NOT_EDITABLE',
                    'message': 'Only draft messages can be edited',
                    'suggestions': ['Create a new message instead']
                }
            }), 400
        
        data = request.get_json()
        if not data:
            return jsonify({
                'error': {
                    'code': 'INVALID_REQUEST',
                    'message': 'Request must contain JSON data',
                    'suggestions': ['Ensure Content-Type is application/json']
                }
            }), 400
        
        # Update fields
        if 'content' in data:
            message.content = data['content'].strip()
        if 'recipient_email' in data:
            message.recipient_email = data['recipient_email'].strip()
        if 'subject' in data:
            message.subject = data['subject'].strip()
        
        db.session.commit()
        
        return jsonify({
            'message': 'Message updated successfully',
            'data': message.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Update message error: {e}")
        return jsonify({
            'error': {
                'code': 'UPDATE_MESSAGE_FAILED',
                'message': 'Failed to update message',
                'suggestions': ['Please try again']
            }
        }), 500

@messages_bp.route('/<int:message_id>', methods=['DELETE'])
@login_or_token_required
def delete_message(message_id):
    """Delete message"""
    try:
        message = Message.query.filter_by(
            id=message_id, 
            user_id=current_user.id
        ).first()
        
        if not message:
            return jsonify({
                'error': {
                    'code': 'MESSAGE_NOT_FOUND',
                    'message': 'Message not found',
                    'suggestions': ['Check the message ID']
                }
            }), 404
        
        # Delete associated audio files from disk
        for audio_file in message.audio_files:
            audio_file.delete_file()
        
        # Delete message from database (cascade will handle audio_files)
        db.session.delete(message)
        db.session.commit()
        
        return jsonify({
            'message': 'Message deleted successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Delete message error: {e}")
        return jsonify({
            'error': {
                'code': 'DELETE_MESSAGE_FAILED',
                'message': 'Failed to delete message',
                'suggestions': ['Please try again']
            }
        }), 500

@messages_bp.route('/<int:message_id>/audio', methods=['POST'])
@login_or_token_required
def upload_audio(message_id):
    """Upload audio file for message"""
    try:
        message = Message.query.filter_by(
            id=message_id, 
            user_id=current_user.id
        ).first()
        
        if not message:
            return jsonify({
                'error': {
                    'code': 'MESSAGE_NOT_FOUND',
                    'message': 'Message not found',
                    'suggestions': ['Check the message ID']
                }
            }), 404
        
        if 'audio' not in request.files:
            return jsonify({
                'error': {
                    'code': 'NO_AUDIO_FILE',
                    'message': 'No audio file provided',
                    'suggestions': ['Upload an audio file']
                }
            }), 400
        
        file = request.files['audio']
        
        if file.filename == '':
            return jsonify({
                'error': {
                    'code': 'EMPTY_FILENAME',
                    'message': 'No file selected',
                    'suggestions': ['Select an audio file to upload']
                }
            }), 400
        
        # Generate secure filename
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        
        # Save file
        upload_folder = current_app.config['UPLOAD_FOLDER']
        os.makedirs(upload_folder, exist_ok=True)
        file_path = os.path.join(upload_folder, unique_filename)
        file.save(file_path)
        
        # Get file info
        file_size = os.path.getsize(file_path)
        
        # Create audio file record
        audio_file = AudioFile(
            message_id=message.id,
            file_path=file_path,
            file_size=file_size,
            format=os.path.splitext(filename)[1].lower()
        )
        
        db.session.add(audio_file)
        
        # Update message audio path
        message.audio_file_path = file_path
        
        db.session.commit()
        
        return jsonify({
            'message': 'Audio file uploaded successfully',
            'audio_file': audio_file.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Upload audio error: {e}")
        return jsonify({
            'error': {
                'code': 'UPLOAD_AUDIO_FAILED',
                'message': 'Failed to upload audio file',
                'suggestions': ['Please try again with a different file']
            }
        }), 500

@messages_bp.route('/send', methods=['POST'])
@login_or_token_required
def send_message():
    """Send message via email"""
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
        
        message_id = data.get('message_id')
        recipient_email = data.get('recipient_email', '').strip()
        subject = data.get('subject', '').strip()
        
        if message_id:
            # Send existing message
            message = Message.query.filter_by(
                id=message_id, 
                user_id=current_user.id
            ).first()
            
            if not message:
                return jsonify({
                    'error': {
                        'code': 'MESSAGE_NOT_FOUND',
                        'message': 'Message not found',
                        'suggestions': ['Check the message ID']
                    }
                }), 404
            
            # Use message data
            content = message.content
            recipient_email = recipient_email or message.recipient_email
            subject = subject or message.subject
        else:
            # Send new message directly
            content = data.get('content', '').strip()
        
        if not recipient_email:
            return jsonify({
                'error': {
                    'code': 'NO_RECIPIENT',
                    'message': 'Recipient email is required',
                    'suggestions': ['Provide a recipient email address']
                }
            }), 400
        
        if not content:
            return jsonify({
                'error': {
                    'code': 'NO_CONTENT',
                    'message': 'Message content is required',
                    'suggestions': ['Provide message content']
                }
            }), 400
        
        # Import here to avoid circular imports
        from flask_mail import Message as MailMessage
        from extensions import mail
        
        # Create email message
        email_subject = subject or f"Voice Message from {current_user.username}"
        
        msg = MailMessage(
            subject=email_subject,
            sender=current_app.config.get('MAIL_DEFAULT_SENDER'),
            recipients=[recipient_email]
        )
        
        # Email body
        msg.body = f"""
Voice Message from {current_user.username}

{content}

---
Sent via Voice Messaging System
        """.strip()
        
        # Send email
        try:
            # Check if mock email mode is enabled
            mock_email = os.environ.get('MOCK_EMAIL', 'false').lower() == 'true'
            
            if mock_email:
                # Mock email sending for development
                current_app.logger.info(f"MOCK EMAIL SENT to {recipient_email}")
                current_app.logger.info(f"Subject: {email_subject}")
                current_app.logger.info(f"Content: {content}")
                print(f"\n📧 MOCK EMAIL SENT:")
                print(f"To: {recipient_email}")
                print(f"Subject: {email_subject}")
                print(f"Content: {content}")
                print("=" * 50)
            else:
                # Check if mail is configured
                if not current_app.config.get('MAIL_USERNAME'):
                    return jsonify({
                        'error': {
                            'code': 'EMAIL_NOT_CONFIGURED',
                            'message': 'Email service is not configured',
                            'suggestions': ['Configure MAIL_USERNAME and MAIL_PASSWORD in .env file, or set MOCK_EMAIL=true for testing']
                        }
                    }), 500
                
                # Try to send real email
                mail.send(msg)
                current_app.logger.info(f"Email sent successfully to {recipient_email}")
                
        except Exception as mail_error:
            current_app.logger.error(f"Email sending failed: {mail_error}")
            
            # Offer mock email as fallback
            return jsonify({
                'error': {
                    'code': 'EMAIL_SEND_FAILED',
                    'message': f'Failed to send email: {str(mail_error)}',
                    'suggestions': [
                        'Check your Gmail app password configuration',
                        'Make sure 2-Factor Authentication is enabled',
                        'Set MOCK_EMAIL=true in .env for testing without real email'
                    ]
                }
            }), 500
        
        # Update message status if it was an existing message
        if message_id and message:
            message.mark_as_sent()
            message.recipient_email = recipient_email
            message.subject = subject
            db.session.commit()
        
        return jsonify({
            'message': 'Email sent successfully',
            'recipient': recipient_email,
            'subject': email_subject
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Send message error: {e}")
        return jsonify({
            'error': {
                'code': 'SEND_MESSAGE_FAILED',
                'message': 'Failed to send message',
                'suggestions': ['Please try again']
            }
        }), 500