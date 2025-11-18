"""
Email receiver blueprint - Fetch incoming emails via IMAP
"""
from flask import Blueprint, request, jsonify, current_app
from flask_login import login_required, current_user
from models import Message, MessageType, User
from extensions import db
from utils.auth import login_or_token_required
from datetime import datetime
import imaplib
import email
from email.header import decode_header
import os

email_receiver_bp = Blueprint('email_receiver', __name__)

def decode_email_subject(subject):
    """Decode email subject"""
    if subject is None:
        return "No Subject"
    
    decoded_parts = decode_header(subject)
    decoded_subject = ""
    
    for part, encoding in decoded_parts:
        if isinstance(part, bytes):
            try:
                decoded_subject += part.decode(encoding or 'utf-8')
            except:
                decoded_subject += part.decode('utf-8', errors='ignore')
        else:
            decoded_subject += str(part)
    
    return decoded_subject

def get_email_body(msg):
    """Extract email body from message"""
    body = ""
    
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition"))
            
            if content_type == "text/plain" and "attachment" not in content_disposition:
                try:
                    body = part.get_payload(decode=True).decode()
                    break
                except:
                    pass
            elif content_type == "text/html" and not body and "attachment" not in content_disposition:
                try:
                    body = part.get_payload(decode=True).decode()
                except:
                    pass
    else:
        try:
            body = msg.get_payload(decode=True).decode()
        except:
            body = str(msg.get_payload())
    
    return body

@email_receiver_bp.route('/fetch-emails', methods=['POST'])
@login_or_token_required
def fetch_emails():
    """
    Fetch new emails from IMAP server and create received messages
    """
    try:
        # Get IMAP credentials from environment or request
        data = request.get_json(silent=True) or {}
        
        imap_server = os.environ.get('IMAP_SERVER') or data.get('imap_server') or 'imap.gmail.com'
        imap_port = int(os.environ.get('IMAP_PORT', 993))
        email_address = os.environ.get('MAIL_USERNAME') or data.get('email_address')
        email_password = os.environ.get('MAIL_PASSWORD') or data.get('email_password')
        
        if not email_address or not email_password:
            return jsonify({
                'error': {
                    'code': 'MISSING_CREDENTIALS',
                    'message': 'Email credentials not configured',
                    'suggestions': [
                        'Set MAIL_USERNAME and MAIL_PASSWORD in .env file',
                        'Or provide email_address and email_password in request'
                    ]
                }
            }), 400
        
        # Connect to IMAP server
        current_app.logger.info(f"Connecting to IMAP server: {imap_server}")
        
        try:
            # Add timeout to prevent hanging
            import socket
            socket.setdefaulttimeout(30)  # 30 second timeout
            
            mail = imaplib.IMAP4_SSL(imap_server, imap_port)
            mail.login(email_address, email_password)
        except imaplib.IMAP4.error as e:
            return jsonify({
                'error': {
                    'code': 'IMAP_LOGIN_FAILED',
                    'message': f'Failed to login to email server: {str(e)}',
                    'suggestions': [
                        'Check your email credentials',
                        'For Gmail: Enable IMAP in settings',
                        'For Gmail: Use App Password, not regular password',
                        'Check if "Less secure app access" is enabled (if needed)'
                    ]
                }
            }), 401
        
        # Select inbox
        mail.select('INBOX')
        
        # Search for unread emails
        status, messages = mail.search(None, 'UNSEEN')
        
        if status != 'OK':
            mail.logout()
            return jsonify({
                'error': {
                    'code': 'SEARCH_FAILED',
                    'message': 'Failed to search for emails'
                }
            }), 500
        
        email_ids = messages[0].split()
        
        if not email_ids:
            mail.logout()
            return jsonify({
                'success': True,
                'message': 'No new emails found',
                'data': {
                    'count': 0,
                    'emails': []
                }
            }), 200
        
        # Limit to last 10 emails
        email_ids = email_ids[-10:]
        
        created_messages = []
        
        for email_id in email_ids:
            try:
                # Fetch email
                status, msg_data = mail.fetch(email_id, '(RFC822)')
                
                if status != 'OK':
                    continue
                
                # Parse email
                raw_email = msg_data[0][1]
                msg = email.message_from_bytes(raw_email)
                
                # Extract sender
                sender = msg.get('From', 'Unknown')
                
                # Extract subject
                subject = decode_email_subject(msg.get('Subject'))
                
                # Extract body
                body = get_email_body(msg)
                
                # Clean body (remove excessive whitespace)
                body = '\n'.join(line.strip() for line in body.split('\n') if line.strip())
                
                # Limit body length
                if len(body) > 5000:
                    body = body[:5000] + "\n\n[Message truncated...]"
                
                # Create received message
                new_message = Message(
                    user_id=current_user.id,
                    content=body,
                    recipient_email=current_user.email,
                    subject=f"{subject} (from {sender})"
                )
                
                new_message.message_type = MessageType.RECEIVED
                new_message.is_read = False
                new_message.created_at = datetime.utcnow()
                
                db.session.add(new_message)
                db.session.flush()  # Flush to get the ID
                
                created_messages.append({
                    'id': new_message.id,
                    'sender': sender,
                    'subject': subject,
                    'preview': body[:100] + '...' if len(body) > 100 else body
                })
                
                current_app.logger.info(f"Created received message from {sender}")
                
            except Exception as e:
                current_app.logger.error(f"Error processing email {email_id}: {e}")
                continue
        
        # Commit all messages
        db.session.commit()
        
        # Logout from IMAP
        mail.logout()
        
        return jsonify({
            'success': True,
            'message': f'Successfully fetched {len(created_messages)} new emails',
            'data': {
                'count': len(created_messages),
                'emails': created_messages
            }
        }), 200
        
    except Exception as e:
        db.session.rollback()
        import traceback
        error_trace = traceback.format_exc()
        current_app.logger.error(f"Fetch emails error: {e}")
        current_app.logger.error(f"Traceback: {error_trace}")
        
        # Print to console for debugging
        print(f"\n❌ EMAIL FETCH ERROR:")
        print(f"Error: {e}")
        print(f"Type: {type(e).__name__}")
        print(f"Traceback:\n{error_trace}")
        
        return jsonify({
            'error': {
                'code': 'FETCH_EMAILS_FAILED',
                'message': f'Failed to fetch emails: {str(e)}',
                'error_type': type(e).__name__,
                'details': str(e),
                'suggestions': [
                    'Check your internet connection',
                    'Verify IMAP is enabled in your email settings',
                    'Check email credentials are correct',
                    f'Error type: {type(e).__name__}'
                ]
            }
        }), 500


@email_receiver_bp.route('/demo-received', methods=['POST'])
@login_or_token_required
def create_demo_received():
    """Create a demo received message for testing"""
    try:
        # Create a demo received message
        new_message = Message(
            user_id=current_user.id,
            content="This is a demo received message. In a real scenario, this would come from another user or an incoming email.",
            recipient_email=current_user.email,
            subject="Demo Received Message"
        )
        
        new_message.message_type = MessageType.RECEIVED
        new_message.is_read = False
        new_message.created_at = datetime.utcnow()
        
        db.session.add(new_message)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Demo received message created',
            'data': {
                'message_id': new_message.id,
                'subject': new_message.subject
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'error': {
                'code': 'CREATE_DEMO_FAILED',
                'message': str(e)
            }
        }), 500

@email_receiver_bp.route('/check-new-emails', methods=['GET'])
@login_or_token_required
def check_new_emails():
    """
    Quick check for new emails (returns count only)
    """
    try:
        imap_server = os.environ.get('IMAP_SERVER', 'imap.gmail.com')
        imap_port = int(os.environ.get('IMAP_PORT', 993))
        email_address = os.environ.get('MAIL_USERNAME')
        email_password = os.environ.get('MAIL_PASSWORD')
        
        if not email_address or not email_password:
            return jsonify({
                'error': {
                    'code': 'MISSING_CREDENTIALS',
                    'message': 'Email credentials not configured'
                }
            }), 400
        
        # Connect to IMAP
        mail = imaplib.IMAP4_SSL(imap_server, imap_port)
        mail.login(email_address, email_password)
        mail.select('INBOX')
        
        # Count unread emails
        status, messages = mail.search(None, 'UNSEEN')
        email_ids = messages[0].split()
        
        mail.logout()
        
        return jsonify({
            'success': True,
            'data': {
                'unread_count': len(email_ids)
            }
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Check emails error: {e}")
        return jsonify({
            'error': {
                'code': 'CHECK_FAILED',
                'message': str(e)
            }
        }), 500
