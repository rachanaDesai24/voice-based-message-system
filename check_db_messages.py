"""Check messages directly in database"""
from app import create_app
from models import Message, MessageType, User
from extensions import db

app = create_app()

with app.app_context():
    # Get testuser
    user = User.query.filter_by(username='testuser').first()
    
    if user:
        print(f"User: {user.username} (ID: {user.id})")
        
        # Count by type
        draft_count = Message.query.filter_by(user_id=user.id, message_type=MessageType.DRAFT).count()
        sent_count = Message.query.filter_by(user_id=user.id, message_type=MessageType.SENT).count()
        received_count = Message.query.filter_by(user_id=user.id, message_type=MessageType.RECEIVED).count()
        
        print(f"\nMessage Counts:")
        print(f"  DRAFT: {draft_count}")
        print(f"  SENT: {sent_count}")
        print(f"  RECEIVED: {received_count}")
        
        # List received messages
        received_msgs = Message.query.filter_by(user_id=user.id, message_type=MessageType.RECEIVED).all()
        
        if received_msgs:
            print(f"\nReceived Messages:")
            for msg in received_msgs:
                print(f"  - ID: {msg.id}")
                print(f"    Subject: {msg.subject}")
                print(f"    Type: {msg.message_type.value if msg.message_type else 'None'}")
                print()
    else:
        print("User 'testuser' not found")
