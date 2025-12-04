"""
Create a test account directly in the database
"""
from app import create_app
from extensions import db
from models.user import User
import random

app = create_app()

with app.app_context():
    # Generate unique test account
    random_num = random.randint(10000, 99999)
    username = f"testuser{random_num}"
    email = f"test{random_num}@gmail.com"
    password = "Test1234!"
    
    # Check if user already exists
    existing_user = User.query.filter(
        (User.username == username) | (User.email == email)
    ).first()
    
    if existing_user:
        print(f"❌ User already exists: {username}")
    else:
        # Create new user
        user = User(username, email, password)
        db.session.add(user)
        db.session.commit()
        
        print("✅ Test account created successfully!")
        print(f"Username: {username}")
        print(f"Email: {email}")
        print(f"Password: {password}")
        print("\nYou can now login with these credentials!")