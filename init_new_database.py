"""Initialize the new database"""
from app import create_app
from extensions import db

print("Initializing new database...")
print("Database URL: postgresql://...ep-patient-tree-adyh08uy...")

app = create_app()

with app.app_context():
    print("\nCreating tables...")
    db.create_all()
    print("✅ Database tables created successfully!")
    
    print("\nDatabase is ready to use!")
    print("You can now start the application with: python app.py")
