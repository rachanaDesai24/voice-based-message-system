# 🗄️ Setup New Neon Database

## Current Situation

You've switched to a new Neon database, but it's empty (no tables, no data).

## Solution: Let Flask Create Tables Automatically

Flask-SQLAlchemy will create tables automatically when you first access the application.

## Steps to Setup

### Step 1: Access the Application
Go to: **http://127.0.0.1:5000**

The application is already running and will create tables on first access.

### Step 2: Register a New User
1. Click "Register" or go to: http://127.0.0.1:5000/register
2. Fill in:
   - **Username:** Rachana (or any name)
   - **Email:** rd8564466@gmail.com
   - **Password:** Rachana@123
3. Click "Register"

This will automatically:
- Create the `users` table
- Create the `messages` table
- Create the `audio_files` table
- Create the `user_sessions` table
- Insert your first user

### Step 3: Login
1. Go to: http://127.0.0.1:5000/login
2. Login with your credentials
3. You'll see the dashboard

### Step 4: Test the Application
- **Send a message:** Go to Compose
- **Create received message:** Click "CREATE DEMO RECEIVED MESSAGE" button
- **Check inbox:** Go to Inbox

## Alternative: Use Migration Script

If you prefer to create tables manually:

```bash
python setup_database.py
```

This will:
1. Drop existing tables (if any)
2. Create all required tables
3. Verify the setup

## Verify Database Connection

To check if the database is connected:

```bash
python -c "from app import create_app; from extensions import db; app = create_app(); app.app_context().push(); print('Database:', db.engine.url); print('Connected:', db.engine.connect())"
```

## Current Database

**Connection String:**
```
postgresql://neondb_owner:npg_lbJKAQC0BGk4@ep-patient-tree-adyh08uy-pooler.c-2.us-east-1.aws.neon.tech/neondb
```

**Status:**
- ✅ Application connected
- ✅ Ready to create tables
- ⏳ Waiting for first user registration

## Why Is It Empty?

This is a **brand new database**. The old database had:
- User: testuser
- 3 received messages
- 1 sent message
- 1 draft message

The new database has:
- Nothing yet (fresh start)

You need to register and create data again.

## Quick Start

1. **Go to:** http://127.0.0.1:5000/register
2. **Register** a new account
3. **Login** and start using
4. **Create messages** to populate the database

That's it! The tables will be created automatically when you register.

---

**The database is ready - just register a new user to get started!** 🚀
