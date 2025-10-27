#!/usr/bin/env python3
"""
Complete SendGrid setup guide and test script
"""
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv
import webbrowser

load_dotenv()

def open_sendgrid_signup():
    """Open SendGrid signup page"""
    print("🌐 Opening SendGrid signup page...")
    try:
        webbrowser.open('https://signup.sendgrid.com/')
        print("✅ SendGrid signup page opened in your browser")
    except:
        print("❌ Could not open browser. Please go to: https://signup.sendgrid.com/")

def show_setup_instructions():
    """Show detailed setup instructions"""
    print("📧 SendGrid Setup Instructions")
    print("=" * 50)
    
    print("\n🔧 Step 1: Create SendGrid Account")
    print("1. Go to https://signup.sendgrid.com/")
    print("2. Sign up with your email (free account)")
    print("3. Verify your email address")
    print("4. Complete the onboarding process")
    
    print("\n🔑 Step 2: Create API Key")
    print("1. Login to SendGrid dashboard")
    print("2. Go to Settings → API Keys")
    print("3. Click 'Create API Key'")
    print("4. Choose 'Restricted Access'")
    print("5. Under 'Mail Send', select 'Full Access'")
    print("6. Name it 'Voice Messaging System'")
    print("7. Click 'Create & View'")
    print("8. COPY the API key (starts with 'SG.')")
    print("   ⚠️  You can only see it once!")
    
    print("\n📧 Step 3: Verify Sender Email")
    print("1. Go to Settings → Sender Authentication")
    print("2. Click 'Verify a Single Sender'")
    print("3. Enter your email address")
    print("4. Fill out the form")
    print("5. Check your email and click verification link")
    
    print("\n📝 Step 4: Update .env File")
    print("Replace these values in your .env file:")
    print("MAIL_PASSWORD=your-sendgrid-api-key")
    print("MAIL_DEFAULT_SENDER=your-verified-email@domain.com")

def test_sendgrid_config():
    """Test SendGrid configuration"""
    print("\n🧪 Testing SendGrid Configuration")
    print("=" * 50)
    
    # Get config from .env
    smtp_server = os.getenv('MAIL_SERVER')
    port = int(os.getenv('MAIL_PORT', 587))
    username = os.getenv('MAIL_USERNAME')
    api_key = os.getenv('MAIL_PASSWORD')
    sender_email = os.getenv('MAIL_DEFAULT_SENDER')
    
    print(f"SMTP Server: {smtp_server}")
    print(f"Port: {port}")
    print(f"Username: {username}")
    print(f"API Key: {'*' * len(api_key) if api_key else 'NOT SET'}")
    print(f"Sender: {sender_email}")
    print()
    
    # Check if configuration is complete
    if api_key == "your-sendgrid-api-key-here":
        print("❌ Please update MAIL_PASSWORD with your SendGrid API key")
        return False
    
    if sender_email == "your-verified-email@domain.com":
        print("❌ Please update MAIL_DEFAULT_SENDER with your verified email")
        return False
    
    if not api_key or not api_key.startswith('SG.'):
        print("❌ Invalid SendGrid API key format (should start with 'SG.')")
        return False
    
    # Test email sending
    try:
        print("🔄 Testing SendGrid SMTP connection...")
        
        # Create test message
        message = MIMEMultipart("alternative")
        message["Subject"] = "🎉 Voice Messaging System - SendGrid Test"
        message["From"] = sender_email
        message["To"] = sender_email  # Send to yourself for testing
        
        # Email content
        text = f"""
        🎉 SUCCESS! SendGrid is working perfectly!
        
        Your Voice Messaging System can now send real emails through SendGrid.
        
        Configuration Details:
        ✅ SMTP Server: {smtp_server}
        ✅ Port: {port}
        ✅ Authentication: API Key
        ✅ Sender: {sender_email}
        
        Benefits:
        • 100 free emails per day
        • Excellent deliverability
        • No authentication issues
        • Professional email service
        
        Your voice messaging system is now ready for production!
        
        ---
        Sent from Voice Messaging System via SendGrid
        """
        
        part = MIMEText(text, "plain")
        message.attach(part)
        
        # Send email
        print("🔐 Connecting to SendGrid...")
        context = ssl.create_default_context()
        
        with smtplib.SMTP(smtp_server, port) as server:
            print("🔄 Starting TLS...")
            server.starttls(context=context)
            
            print("🔑 Authenticating with API key...")
            server.login(username, api_key)
            
            print("📧 Sending test email...")
            server.sendmail(sender_email, sender_email, message.as_string())
            
        print("✅ SUCCESS! Test email sent successfully!")
        print(f"📬 Check your inbox: {sender_email}")
        print("\n🎉 SendGrid is configured and working!")
        
        # Update .env to enable real email
        update_env_for_real_email()
        
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print("❌ AUTHENTICATION ERROR!")
        print(f"Error: {e}")
        print("\n🔧 Check:")
        print("1. API key is correct and starts with 'SG.'")
        print("2. API key has 'Mail Send' permissions")
        print("3. Sender email is verified in SendGrid")
        return False
        
    except Exception as e:
        print("❌ ERROR!")
        print(f"Error: {e}")
        return False

def update_env_for_real_email():
    """Enable real email sending in .env"""
    try:
        with open('.env', 'r') as f:
            content = f.read()
        
        content = content.replace('MOCK_EMAIL=true', 'MOCK_EMAIL=false')
        
        with open('.env', 'w') as f:
            f.write(content)
            
        print("✅ Updated .env: MOCK_EMAIL=false")
        print("🚀 Real email sending is now ENABLED!")
        
    except Exception as e:
        print(f"❌ Failed to update .env: {e}")

def main():
    """Main setup flow"""
    print("🚀 SendGrid Setup for Voice Messaging System")
    print("=" * 60)
    
    # Check current configuration
    api_key = os.getenv('MAIL_PASSWORD', '')
    sender_email = os.getenv('MAIL_DEFAULT_SENDER', '')
    
    if api_key == "your-sendgrid-api-key-here" or sender_email == "your-verified-email@domain.com":
        print("📋 SendGrid account setup required")
        show_setup_instructions()
        
        print("\n" + "=" * 60)
        choice = input("Have you completed the SendGrid setup? (y/n): ")
        
        if choice.lower() != 'y':
            print("\n📝 Complete the setup steps above, then run this script again")
            print("Command: python sendgrid_setup_guide.py")
            return
    
    # Test configuration
    if test_sendgrid_config():
        print("\n🎯 Next Steps:")
        print("1. Restart your Flask app: python app.py")
        print("2. Test sending messages through the web interface")
        print("3. Recipients will receive real emails!")
        print("\n🎉 Your Voice Messaging System is production-ready!")
    else:
        print("\n❌ Setup incomplete. Please fix the issues above.")

if __name__ == "__main__":
    main()