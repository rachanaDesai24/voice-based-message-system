"""
Check what users exist in the database
"""
from app import create_app
from extensions import db
from models.user import User

app = create_app()

with app.app_context():
    users = User.query.all()
    
    print("\n" + "="*50)
    print("USERS IN DATABASE:")
    print("="*50)
    
    if not users:
        print("No users found in database")
    else:
        for user in users:
            print(f"\nUsername: {user.username}")
            print(f"Email: {user.email}")
            print(f"Created: {user.created_at}")
            print("-" * 30)
    
    print(f"\nTotal users: {len(users)}")
    print("="*50)
    
    print("\n💡 TIP: To register successfully, use a username that's NOT in the list above!")
    print("Examples of NEW usernames you can try:")
    print("  - user123")
    print("  - testuser456")
    print("  - myname789")
    print("  - john2024")
    print("  - etc.")
