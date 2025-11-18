"""Create database tables in Neon"""
import sys
from app import create_app
from extensions import db

print("=" * 70)
print("Creating tables in Neon database...")
print("=" * 70)

app = create_app()

try:
    with app.app_context():
        print("\n📊 Database URL:")
        print(f"   {str(db.engine.url).replace('npg_lbJKAQC0BGk4', '***')}")
        
        print("\n🔨 Creating tables...")
        db.create_all()
        
        print("\n✅ Tables created successfully!")
        
        # Verify
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        print(f"\n📋 Tables in database ({len(tables)}):")
        for table in tables:
            print(f"   ✓ {table}")
        
        print("\n" + "=" * 70)
        print("✅ SUCCESS! Database is ready to use!")
        print("=" * 70)
        print("\n🚀 Next steps:")
        print("   1. Go to: http://127.0.0.1:5000/register")
        print("   2. Register a new user")
        print("   3. Start using the application!")
        
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
