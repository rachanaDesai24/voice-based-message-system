@echo off
echo ========================================
echo Voice-Based Messaging System Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo ✅ Python is installed
echo.

REM Check if Git is installed
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Git is not installed
    echo Please install Git from https://git-scm.com/download/win
    pause
    exit /b 1
)

echo ✅ Git is installed
echo.

REM Create virtual environment
echo 🔧 Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment created
echo.

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo 🔧 Installing required packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install requirements
    pause
    exit /b 1
)

echo ✅ Packages installed successfully
echo.

REM Copy environment file
echo 🔧 Setting up configuration...
if not exist .env (
    copy .env.example .env
    echo ✅ Configuration file created (.env)
) else (
    echo ⚠️  Configuration file (.env) already exists
)
echo.

REM Set up database
echo 🔧 Setting up database...
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('✅ Database setup complete!')"
if %errorlevel% neq 0 (
    echo ERROR: Database setup failed
    pause
    exit /b 1
)

echo.
echo ========================================
echo 🎉 INSTALLATION COMPLETE!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env file if you want to configure email
echo 2. Run the application: python app.py
echo 3. Open your browser to: http://localhost:5000
echo.
echo For email configuration help, run: python sendgrid_setup_guide.py
echo.
echo Press any key to start the application now...
pause >nul

echo 🚀 Starting the application...
python app.py