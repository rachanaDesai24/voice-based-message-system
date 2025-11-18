# 🚀 Installation Guide - Voice-Based Messaging System

This guide will help you install and set up the Voice-Based Messaging System on any Windows, Mac, or Linux computer.

## 📋 Prerequisites

Before starting, make sure you have:
- A computer with internet connection
- Administrator/admin privileges on the computer
- A microphone (built-in or external)
- A modern web browser (Chrome, Firefox, Safari, or Edge)

## 🔧 Step-by-Step Installation

### Step 1: Install Python

#### Windows:
1. Go to https://www.python.org/downloads/
2. Download Python 3.8 or higher (latest version recommended)
3. **IMPORTANT**: During installation, check "Add Python to PATH"
4. Click "Install Now"
5. Verify installation by opening Command Prompt and typing:
   ```cmd
   python --version
   ```

#### Mac:
1. Install Homebrew (if not already installed):
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
2. Install Python:
   ```bash
   brew install python
   ```

#### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

### Step 2: Install Git

#### Windows:
1. Go to https://git-scm.com/download/win
2. Download and install Git for Windows
3. Use default settings during installation

#### Mac:
```bash
brew install git
```

#### Linux:
```bash
sudo apt install git
```

### Step 3: Download the Project

1. **Open Terminal/Command Prompt**
2. **Navigate to where you want to install** (e.g., Desktop):
   ```bash
   cd Desktop
   ```
3. **Clone the project**:
   ```bash
   git clone https://github.com/rachanadesai/Voice-Based-Message-System-for-Disable-people.git
   ```
4. **Enter the project folder**:
   ```bash
   cd Voice-Based-Message-System-for-Disable-people
   ```

### Step 4: Set Up Python Environment

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**:
   
   **Windows:**
   ```cmd
   venv\Scripts\activate
   ```
   
   **Mac/Linux:**
   ```bash
   source venv/bin/activate
   ```

3. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

### Step 5: Configure the Application

1. **Copy the environment template**:
   ```bash
   cp .env.example .env
   ```
   
   **Windows (if cp doesn't work):**
   ```cmd
   copy .env.example .env
   ```

2. **Edit the .env file** using any text editor (Notepad, VS Code, etc.):
   
   **For Development/Testing (Easiest)**:
   ```env
   # Keep MOCK_EMAIL=true for testing without real email
   MOCK_EMAIL=true
   
   # Use the included database (no changes needed)
   DATABASE_URL=postgresql://neondb_owner:npg_j6CazAgND9VU@ep-lingering-recipe-adkwz5ck-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
   
   # Generate a secret key
   SECRET_KEY=your-unique-secret-key-here-change-this
   ```

   **For Production with Real Email (SendGrid)**:
   ```env
   MOCK_EMAIL=false
   MAIL_SERVER=smtp.sendgrid.net
   MAIL_PORT=587
   MAIL_USE_TLS=true
   MAIL_USERNAME=apikey
   MAIL_PASSWORD=your-sendgrid-api-key
   MAIL_DEFAULT_SENDER=your-verified-email@domain.com
   ```

### Step 6: Set Up the Database

```bash
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('Database setup complete!')"
```

### Step 7: Test the Installation

1. **Run the application**:
   ```bash
   python app.py
   ```

2. **Open your web browser** and go to:
   ```
   http://localhost:5000
   ```

3. **Test the features**:
   - Register a new account
   - Try voice recording (allow microphone access)
   - Compose a test message
   - Check that everything works

## 🎯 Quick Setup Script

I've created an automated setup script for easier installation:

### Windows Users:
```cmd
# Download and run the setup script
curl -o setup.bat https://raw.githubusercontent.com/rachanadesai/Voice-Based-Message-System-for-Disable-people/main/setup.bat
setup.bat
```

### Mac/Linux Users:
```bash
# Download and run the setup script
curl -o setup.sh https://raw.githubusercontent.com/rachanadesai/Voice-Based-Message-System-for-Disable-people/main/setup.sh
chmod +x setup.sh
./setup.sh
```

## 📧 Email Configuration (Optional)

### For Testing (Recommended for first-time users):
- Keep `MOCK_EMAIL=true` in your `.env` file
- The system will simulate sending emails
- Perfect for learning and testing the system

### For Real Email Sending:

#### Option 1: SendGrid (Recommended)
1. Sign up at https://sendgrid.com/ (free account)
2. Verify your email address
3. Create an API key:
   - Go to Settings → API Keys
   - Create new key with "Mail Send" permission
   - Copy the API key (starts with "SG.")
4. Update `.env` file:
   ```env
   MOCK_EMAIL=false
   MAIL_PASSWORD=your-sendgrid-api-key
   MAIL_DEFAULT_SENDER=your-verified-email@domain.com
   ```

#### Option 2: Gmail
1. Enable 2-Factor Authentication on Gmail
2. Generate an App Password:
   - Google Account → Security → App passwords
   - Create password for "Mail"
3. Update `.env` file:
   ```env
   MAIL_SERVER=smtp.gmail.com
   MAIL_USERNAME=your-email@gmail.com
   MAIL_PASSWORD=your-app-password
   MAIL_DEFAULT_SENDER=your-email@gmail.com
   MOCK_EMAIL=false
   ```

## 🔧 Troubleshooting

### Common Issues:

#### "Python not found"
- **Solution**: Reinstall Python and make sure to check "Add Python to PATH"

#### "Permission denied"
- **Windows**: Run Command Prompt as Administrator
- **Mac/Linux**: Use `sudo` before commands if needed

#### "Module not found"
- **Solution**: Make sure virtual environment is activated:
  ```bash
  # Windows
  venv\Scripts\activate
  
  # Mac/Linux
  source venv/bin/activate
  ```

#### "Port already in use"
- **Solution**: Change the port in `app.py`:
  ```python
  app.run(host='0.0.0.0', port=5001, debug=True)  # Changed from 5000 to 5001
  ```

#### Microphone not working
- **Solution**: 
  - Allow microphone access in browser
  - Check browser settings for microphone permissions
  - Use HTTPS in production (required for microphone access)

### Getting Help:

1. **Check the logs**: Look at the terminal/command prompt for error messages
2. **Test email configuration**: Run `python sendgrid_setup_guide.py`
3. **Run tests**: `python -m pytest tests/`
4. **Contact support**: Create an issue on GitHub or email rd8564466@gmail.com

## 🚀 Running the Application

### Development Mode:
```bash
python app.py
```
Access at: http://localhost:5000

### Production Mode:
```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 🔄 Updating the Application

To get the latest updates:
```bash
git pull origin main
pip install -r requirements.txt
```

## 📱 Browser Requirements

- **Chrome/Chromium**: Recommended (best speech recognition support)
- **Firefox**: Full support
- **Safari**: Full support
- **Edge**: Full support

**Note**: Microphone access requires HTTPS in production environments.

## 🎉 You're Ready!

Once installation is complete:
1. Open http://localhost:5000 in your browser
2. Register a new account
3. Start using the voice messaging system!

The application is designed to be fully accessible for visually impaired users with:
- Complete keyboard navigation
- Screen reader support
- Voice commands
- Audio feedback for all actions

---

**Need help?** Contact rd8564466@gmail.com or create an issue on GitHub.