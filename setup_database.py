"""Setup the new database with tables"""
from app import create_app
from extensions import db
from models import User, Message, AudioFile, UserSession

print("=" * 70)
print("Setting up new Neon database...")
print("=" * 70)

app = create_app()

with app.app_context():
    print("\n1️⃣ Dropping existing tables (if any)...")
    db.drop_all()
    print("   ✅ Dropped")
    
    print("\n2️⃣ Creating new tables...")
    db.create_all()
    print("   ✅ Created tables:")
    print("      - users")
    print("      - messages")
    print("      - audio_files")
    print("      - user_sessions")
    
    print("\n3️⃣ Verifying tables...")
    from sqlalchemy import inspect
    inspector = inspect(db.engine)
    tables = inspector.get_table_names()
    print(f"   ✅ Found {len(tables)} tables: {', '.join(tables)}")
    
    print("\n" + "=" * 70)
    print("✅ Database setup complete!")
    print("=" * 70)
    print("\nYou can now:")
    print("1. Register a new user at: http://127.0.0.1:5000/register")
    print("2. Login and use the application")
    print("\nApplication is running at: http://127.0.0.1:5000")
