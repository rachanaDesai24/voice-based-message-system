# 🎤 Voice-Based Messaging System for Visually Impaired Users

A comprehensive web application designed specifically for visually impaired users to compose, send, and manage voice messages through an accessible interface with speech recognition and text-to-speech capabilities.

## 🌟 Features

### 🎯 Core Functionality
- **Voice-to-Text Conversion**: Real-time speech recognition for message composition
- **Text-to-Speech**: Audio feedback for all interface elements
- **Email Integration**: Send voice messages as emails to any recipient
- **Message Management**: Save drafts, view sent messages, and organize communications
- **User Authentication**: Secure login and registration system

### ♿ Accessibility Features
- **Auto-Start Voice System**: Voice guidance starts automatically - no button clicks needed!
- **Full Keyboard Navigation**: Complete interface accessible via keyboard
- **Screen Reader Support**: ARIA labels and semantic HTML structure
- **Voice Commands**: Navigate and control the application using voice (Ctrl+Shift+V)
- **Voice Form Filling**: Fill all forms by voice including passwords (Ctrl+Shift+F)
- **Character-by-Character Spelling**: Spell usernames, emails, and passwords for accuracy
- **High Contrast UI**: Modern dark theme with excellent visibility
- **Audio Feedback**: Comprehensive audio cues for all interactions

### 🎨 Modern Interface
- **Sleek Dark Theme**: Professional black design with glass morphism effects
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Intuitive Navigation**: Simple, logical interface flow
- **Visual Indicators**: Clear status updates and progress feedback

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- PostgreSQL database (or use the included Neon cloud database)
- Modern web browser with microphone access

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/rachanadesai/Voice-Based-Message-System-for-Disable-people.git
   cd Voice-Based-Message-System-for-Disable-people
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Set up the database**
   ```bash
   python -c "from app import app, db; app.app_context().push(); db.create_all()"
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   Open your browser to `http://localhost:5000`

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following configuration:

```env
# Flask Configuration
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
FLASK_DEBUG=True

# Database Configuration
DATABASE_URL=your-postgresql-connection-string

# Email Configuration (Choose one)
# Option 1: SendGrid (Recommended)
MAIL_SERVER=smtp.sendgrid.net
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USERNAME=apikey
MAIL_PASSWORD=your-sendgrid-api-key
MAIL_DEFAULT_SENDER=your-verified-email@domain.com

# Option 2: Gmail (Alternative)
# MAIL_SERVER=smtp.gmail.com
# MAIL_PORT=587
# MAIL_USE_TLS=true
# MAIL_USERNAME=your-email@gmail.com
# MAIL_PASSWORD=your-app-password
# MAIL_DEFAULT_SENDER=your-email@gmail.com

# Development Options
MOCK_EMAIL=false  # Set to true for development without real email
```

### Email Service Setup

#### SendGrid (Recommended)
1. Sign up at [SendGrid](https://sendgrid.com/) (free tier: 100 emails/day)
2. Create an API key with Mail Send permissions
3. Verify your sender email address
4. Update `.env` with your API key and verified email

#### Gmail (Alternative)
1. Enable 2-Factor Authentication on your Gmail account
2. Generate an App Password
3. Update `.env` with your Gmail credentials

## 🏗️ Project Structure

```
Voice-Based-Message-System/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── extensions.py         # Flask extensions initialization
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (create from .env.example)
├── .env.example         # Environment variables template
├── models/              # Database models
│   ├── user.py
│   ├── message.py
│   ├── audio_file.py
│   └── user_session.py
├── blueprints/          # Flask blueprints (API routes)
│   ├── auth.py
│   ├── messages.py
│   ├── speech.py
│   └── main.py
├── templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── compose.html
│   └── inbox.html
├── static/              # Static assets
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── voice-interface.js
├── utils/               # Utility functions
│   ├── auth.py
│   └── email_test.py
├── tests/               # Test files
│   ├── test_auth.py
│   ├── test_models.py
│   └── test_speech.py
└── .kiro/              # Kiro IDE specifications
    └── specs/
        └── voice-messaging-system/
            ├── requirements.md
            ├── design.md
            └── tasks.md
```

## 🎮 Usage Guide

### For Visually Impaired Users

#### 🎤 Voice System (Auto-Starts!)
The voice system activates automatically when you open any page - no button clicks needed!

**Keyboard Shortcuts:**
- **Ctrl+Shift+V** - Voice navigation commands (login, register, compose, inbox, dashboard, help)
- **Ctrl+Shift+F** - Voice form filling (automatically fills login, register, compose forms)

**Voice Input Methods:**
1. **Normal Mode**: Say text naturally
   - Username: "john123"
   - Email: "john at gmail dot com"
   - Password: "mypassword"

2. **Spelling Mode**: Say "spell" then spell character-by-character
   - More accurate for passwords and complex inputs
   - Say each character: "j", "o", "h", "n", "1", "2", "3"
   - Say "done" when finished

**Special Words for Spelling:**
- "at" or "at sign" → @
- "dot" or "period" → .
- "underscore" → _
- "dash" or "hyphen" → -
- "exclamation" → !
- "hash" → #
- "dollar" → $

#### 📝 Example: Voice Login
1. Open login page (voice announces page automatically)
2. Press **Ctrl+Shift+F**
3. Say your username (or say "spell" to spell it)
4. Say your password (or say "spell" for character-by-character)
5. Say "yes" to confirm
6. Done! You're logged in!

#### 🔍 Navigation
- Use `Tab` and `Shift+Tab` to navigate between elements
- Press `Enter` or `Space` to activate buttons
- Use arrow keys in lists and menus
- Press **Ctrl+Shift+V** for voice navigation commands

#### ✉️ Composing Messages
1. Press **Ctrl+Shift+V** and say "compose"
2. Press **Ctrl+Shift+F** to fill form by voice
3. Say recipient email (e.g., "jane at yahoo dot com")
4. Say subject
5. Say your message (you have 15 seconds)
6. Say "yes" to send

#### 📥 Managing Messages
- View sent and received messages in inbox
- Listen to message content with text-to-speech
- Navigate with Tab key or voice commands

**For detailed voice instructions, see:** `COMPLETE_VOICE_GUIDE.md` and `VOICE_QUICK_REFERENCE.md`

## 🧪 Testing

### Run Tests
```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_auth.py

# Run with coverage
python -m pytest tests/ --cov=.
```

### Test Email Configuration
```bash
# Test SendGrid setup
python sendgrid_setup_guide.py

# Test email functionality
python test_functionality.py
```

## 🔧 Development

### Setting up Development Environment

1. **Install development dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Enable debug mode**
   ```bash
   export FLASK_ENV=development
   export FLASK_DEBUG=True
   ```

3. **Use mock email for testing**
   ```bash
   # In .env file
   MOCK_EMAIL=true
   ```

### API Endpoints

#### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout

#### Messages
- `GET /api/messages/` - Get user messages
- `POST /api/messages/` - Create new message
- `PUT /api/messages/<id>` - Update message
- `DELETE /api/messages/<id>` - Delete message
- `POST /api/messages/send` - Send message via email

#### Speech
- `POST /api/speech/synthesize` - Text-to-speech conversion
- `POST /api/speech/recognize` - Speech-to-text conversion

## 🛡️ Security Features

- **Password Hashing**: Secure password storage using Werkzeug
- **Session Management**: Secure session handling
- **CSRF Protection**: Cross-site request forgery protection
- **Input Validation**: Comprehensive input sanitization
- **SQL Injection Prevention**: Parameterized queries with SQLAlchemy

## 🌐 Browser Compatibility

- **Chrome/Chromium**: Full support (recommended)
- **Firefox**: Full support
- **Safari**: Full support
- **Edge**: Full support

**Note**: Microphone access requires HTTPS in production environments.

## 📱 Mobile Support

The application is fully responsive and works on mobile devices, though the desktop experience is optimized for accessibility features.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add tests for new features
- Update documentation for API changes
- Ensure accessibility compliance
- Test with screen readers when possible

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Web Speech API** for speech recognition and synthesis
- **Flask** framework for the web application
- **SendGrid** for reliable email delivery
- **PostgreSQL** for robust data storage
- **Accessibility community** for guidance and best practices

## 📞 Support

For support, email rd8564466@gmail.com or create an issue in the GitHub repository.

## 🔄 Version History

- **v1.0.0** - Initial release with core functionality
  - Voice-to-text message composition
  - Email integration
  - Accessibility features
  - Modern UI design
  - User authentication
  - Message management

## 🎯 Future Enhancements

- [ ] Mobile app development
- [ ] Multi-language support
- [ ] Voice message attachments
- [ ] Group messaging
- [ ] Message scheduling
- [ ] Advanced voice commands
- [ ] Integration with popular email clients
- [ ] Offline message composition

---

**Made with ❤️ for the visually impaired community**