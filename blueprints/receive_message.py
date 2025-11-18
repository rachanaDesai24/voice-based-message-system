"""
Blueprint for receiving messages
This allows creating received messages manually or via API
"""
from flask import Blueprint, request, jsonify, current_app
from flask_login import login_required, current_user
from models import Message, MessageType
from extensions import db
from utils.auth import login_or_token_required
from datetime import datetime

receive_bp = Blueprint('receive', __name__)

@receive_bp.route('/receive-message', methods=['POST'])
@login_or_token_required
def receive_message():
    """
    Manually create a received message
    This endpoint allows creating messages that appear as "received"
    """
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
        
        # Extract data
        sender_email = data.get('sender_email', '').strip()
        subject = data.get('subject', 'Voice Message').strip()
        content = data.get('content', '').strip()
        
        # Validate required fields
        if not content:
            return jsonify({
                'error': {
                    'code': 'NO_CONTENT',
                    'message': 'Message content is required',
                    'suggestions': ['Provide message content']
                }
            }), 400
        
        # Create received message
        new_message = Message(
            user_id=current_user.id,
            content=content,
            recipient_email=current_user.email,  # Current user is the recipient
            subject=subject
        )
        
        # Set as received message
        new_message.message_type = MessageType.RECEIVED
        new_message.is_read = False
        new_message.created_at = datetime.utcnow()
        
        # Store sender info in subject if provided
        if sender_email:
            new_message.subject = f"{subject} (from {sender_email})"
        
        db.session.add(new_message)
        db.session.commit()
        
        current_app.logger.info(f"✅ Received message created for user {current_user.id}")
        
        return jsonify({
            'success': True,
            'message': 'Received message created successfully',
            'data': {
                'message_id': new_message.id,
                'sender': sender_email,
                'subject': new_message.subject,
                'created_at': new_message.created_at.isoformat()
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Receive message error: {e}")
        return jsonify({
            'error': {
                'code': 'RECEIVE_MESSAGE_FAILED',
                'message': 'Failed to create received message',
                'details': str(e),
                'suggestions': ['Please try again or contact support']
            }
        }), 500


@receive_bp.route('/simulate-received', methods=['POST'])
@login_or_token_required
def simulate_received():
    """
    Simulate receiving multiple messages for testing
    """
    try:
        data = request.get_json()
        count = data.get('count', 1) if data else 1
        
        if count > 10:
            count = 10  # Limit to 10 messages at once
        
        created_messages = []
        
        for i in range(count):
            message = Message(
                user_id=current_user.id,
                content=f"This is a simulated received message #{i+1}. It contains sample content to test the dashboard display.",
                recipient_email=current_user.email,
                subject=f"Test Received Message #{i+1}"
            )
            message.message_type = MessageType.RECEIVED
            message.is_read = False
            message.created_at = datetime.utcnow()
            
            db.session.add(message)
            created_messages.append(message)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'{count} received messages created successfully',
            'data': {
                'count': count,
                'message_ids': [msg.id for msg in created_messages]
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Simulate received error: {e}")
        return jsonify({
            'error': {
                'code': 'SIMULATE_FAILED',
                'message': 'Failed to simulate received messages',
                'details': str(e)
            }
        }), 500
