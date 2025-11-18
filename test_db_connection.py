"""Test database connection"""
from app import create_app
from extensions import db

print("Testing database connection...")

app = create_app()

with app.app_context():
    try:
        # Test connection
        connection = db.engine.connect()
        print(f"✅ Connected to: {db.engine.url}")
        
        # Check if tables exist
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        if tables:
            print(f"\n✅ Found {len(tables)} tables:")
            for table in tables:
                print(f"   - {table}")
        else:
            print("\n⚠️  No tables found. Creating tables...")
            db.create_all()
            
            # Check again
            tables = inspector.get_table_names()
            print(f"✅ Created {len(tables)} tables:")
            for table in tables:
                print(f"   - {table}")
        
        connection.close()
        print("\n✅ Database is ready!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
