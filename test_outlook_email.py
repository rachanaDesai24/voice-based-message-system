#!/usr/bin/env python3
"""
Outlook SMTP test script
"""
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

def test_outlook_smtp():
    """Test Outlook SMTP connection"""
    
    print("📧 Outlook SMTP Configuration Test")
    print("=" * 50)
    
    # Get credentials from .env
    smtp_server = os.getenv('MAIL_SERVER', 'smtp-mail.outlook.com')
    port = int(os.getenv('MAIL_PORT', 587))
    sender_email = os.getenv('MAIL_USERNAME')
    password = os.getenv('MAIL_PASSWORD')
    
    print(f"SMTP Server: {smtp_server}")
    print(f"Port: {port}")
    print(f"Username: {sender_email}")
    print(f"Password: {'*' * len(password) if password else 'NOT SET'}")
    print()
    
    if not sender_email or not password:
        print("❌ ERROR: Please update MAIL_USERNAME and MAIL_PASSWORD in .env")
        print("\n📝 Required format:")
        print("MAIL_USERNAME=your-email@outlook.com")
        print("MAIL_PASSWORD=your-outlook-password")
        return False
    
    if sender_email == "your-outlook-email@outlook.com":
        print("❌ ERROR: Please replace placeholder email with your actual Outlook email")
        return False
    
    # Test recipient (send to yourself)
    recipient_email = sender_email
    
    try:
        print("🔄 Testing Outlook SMTP connection...")
        
        # Create message
        message = MIMEMultipart("alternative")
        message["Subject"] = "Voice Messaging System - Outlook Test"
        message["From"] = sender_email
        message["To"] = recipient_email
        
        # Email content
        text = f"""
        🎉 SUCCESS! Outlook SMTP is working!
        
        Your Voice Messaging System can now send emails through Outlook.
        
        Configuration Details:
        - SMTP Server: {smtp_server}
        - Port: {port}
        - From: {sender_email}
        - TLS: Enabled
        
        This test was sent from your Voice Messaging System.
        """
        
        part = MIMEText(text, "plain")
        message.attach(part)
        
        # Create secure connection and send
        print("🔐 Connecting to Outlook SMTP...")
        context = ssl.create_default_context()
        
        with smtplib.SMTP(smtp_server, port) as server:
            print("🔄 Starting TLS...")
            server.starttls(context=context)
            
            print("🔑 Logging in...")
            server.login(sender_email, password)
            
            print("📧 Sending test email...")
            server.sendmail(sender_email, recipient_email, message.as_string())
            
        print("✅ SUCCESS! Test email sent successfully!")
        print(f"📬 Check your Outlook inbox: {recipient_email}")
        print("\n🎉 Your Voice Messaging System is ready to send real emails!")
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print("❌ AUTHENTICATION ERROR!")
        print(f"Error: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure you're using the correct Outlook email and password")
        print("2. If using 2FA, you may need an app password:")
        print("   - Go to account.microsoft.com")
        print("   - Security > Advanced security options")
        print("   - App passwords > Create new app password")
        print("3. Try logging into Outlook.com in browser first")
        return False
        
    except smtplib.SMTPConnectError as e:
        print("❌ CONNECTION ERROR!")
        print(f"Error: {e}")
        print("Check your internet connection")
        return False
        
    except Exception as e:
        print("❌ UNEXPECTED ERROR!")
        print(f"Error: {e}")
        return False

def update_env_for_real_email():
    """Update .env to enable real email sending"""
    try:
        with open('.env', 'r') as f:
            content = f.read()
        
        # Enable real email
        content = content.replace('MOCK_EMAIL=true', 'MOCK_EMAIL=false')
        
        with open('.env', 'w') as f:
            f.write(content)
            
        print("✅ Updated .env: MOCK_EMAIL=false")
        print("🚀 Real email sending is now enabled!")
        
    except Exception as e:
        print(f"❌ Failed to update .env: {e}")

if __name__ == "__main__":
    print("🔧 Outlook Email Setup for Voice Messaging System")
    print("=" * 60)
    
    success = test_outlook_smtp()
    
    if success:
        print("\n" + "=" * 60)
        update_env_for_real_email()
        print("\n🎯 Next steps:")
        print("1. Restart your Flask app")
        print("2. Test sending messages through the web interface")
        print("3. Recipients will now receive real emails!")
    else:
        print("\n" + "=" * 60)
        print("❌ Please fix the configuration and try again")
        print("\n📝 Update your .env file with:")
        print("MAIL_USERNAME=your-actual-email@outlook.com")
        print("MAIL_PASSWORD=your-actual-password")