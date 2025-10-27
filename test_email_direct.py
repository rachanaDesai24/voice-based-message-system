#!/usr/bin/env python3
"""
Direct email test script to diagnose Gmail SMTP issues
"""
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_gmail_smtp():
    """Test Gmail SMTP connection and sending"""
    
    # Email configuration from .env
    smtp_server = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
    port = int(os.getenv('MAIL_PORT', 587))
    sender_email = os.getenv('MAIL_USERNAME')
    password = os.getenv('MAIL_PASSWORD')
    
    print("🔧 Email Configuration Test")
    print("=" * 40)
    print(f"SMTP Server: {smtp_server}")
    print(f"Port: {port}")
    print(f"Username: {sender_email}")
    print(f"Password: {'*' * len(password) if password else 'NOT SET'}")
    print()
    
    if not sender_email or not password:
        print("❌ ERROR: Email credentials not properly configured")
        print("Please check MAIL_USERNAME and MAIL_PASSWORD in .env file")
        return False
    
    # Test recipient (sending to yourself for testing)
    recipient_email = sender_email
    
    try:
        print("🔄 Testing SMTP connection...")
        
        # Create message
        message = MIMEMultipart("alternative")
        message["Subject"] = "Voice Messaging System - Email Test"
        message["From"] = sender_email
        message["To"] = recipient_email
        
        # Create the plain-text part
        text = """
        This is a test email from your Voice Messaging System.
        
        If you receive this email, your SMTP configuration is working correctly!
        
        Test Details:
        - Sent from: Voice Messaging System
        - SMTP Server: smtp.gmail.com
        - Port: 587
        - TLS: Enabled
        """
        
        part = MIMEText(text, "plain")
        message.attach(part)
        
        # Create secure connection and send email
        context = ssl.create_default_context()
        
        print("🔐 Connecting to Gmail SMTP server...")
        with smtplib.SMTP(smtp_server, port) as server:
            print("🔄 Starting TLS encryption...")
            server.starttls(context=context)
            
            print("🔑 Logging in...")
            server.login(sender_email, password)
            
            print("📧 Sending test email...")
            text = message.as_string()
            server.sendmail(sender_email, recipient_email, text)
            
        print("✅ SUCCESS! Test email sent successfully!")
        print(f"📬 Check your inbox at: {recipient_email}")
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print("❌ AUTHENTICATION ERROR!")
        print(f"Error: {e}")
        print("\n🔧 Troubleshooting steps:")
        print("1. Make sure 2-Factor Authentication is enabled on your Gmail account")
        print("2. Generate a new App Password:")
        print("   - Go to Google Account settings")
        print("   - Security > 2-Step Verification > App passwords")
        print("   - Generate password for 'Mail' application")
        print("3. Update MAIL_PASSWORD in .env with the new app password")
        return False
        
    except smtplib.SMTPConnectError as e:
        print("❌ CONNECTION ERROR!")
        print(f"Error: {e}")
        print("\n🔧 Check your internet connection and firewall settings")
        return False
        
    except smtplib.SMTPException as e:
        print("❌ SMTP ERROR!")
        print(f"Error: {e}")
        return False
        
    except Exception as e:
        print("❌ UNEXPECTED ERROR!")
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("Gmail SMTP Test for Voice Messaging System")
    print("=" * 50)
    
    success = test_gmail_smtp()
    
    if success:
        print("\n🎉 Email configuration is working!")
        print("You can now send real emails from your Voice Messaging System.")
    else:
        print("\n❌ Email configuration needs to be fixed.")
        print("Follow the troubleshooting steps above.")