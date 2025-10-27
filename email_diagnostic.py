#!/usr/bin/env python3
"""
Comprehensive email diagnostic script
"""
import smtplib
import ssl
import socket
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv

load_dotenv()

def check_gmail_account_status():
    """Check Gmail account configuration"""
    print("🔍 Gmail Account Diagnostic")
    print("=" * 40)
    
    username = os.getenv('MAIL_USERNAME')
    password = os.getenv('MAIL_PASSWORD')
    
    print(f"Email: {username}")
    print(f"Password length: {len(password) if password else 0} characters")
    print(f"Password format: {'Valid app password format' if password and len(password.replace(' ', '')) == 16 else 'Invalid format'}")
    
    if not username or not password:
        print("❌ Missing credentials")
        return False
    
    # Clean password (remove spaces)
    clean_password = password.replace(' ', '')
    print(f"Clean password length: {len(clean_password)}")
    
    return True

def test_network_connectivity():
    """Test network connectivity to Gmail servers"""
    print("\n🌐 Network Connectivity Test")
    print("=" * 40)
    
    try:
        # Test DNS resolution
        import socket
        gmail_ip = socket.gethostbyname('smtp.gmail.com')
        print(f"✅ DNS Resolution: smtp.gmail.com -> {gmail_ip}")
        
        # Test port connectivity
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(10)
        result = sock.connect_ex(('smtp.gmail.com', 587))
        sock.close()
        
        if result == 0:
            print("✅ Port 587 is accessible")
            return True
        else:
            print("❌ Port 587 is blocked")
            return False
            
    except Exception as e:
        print(f"❌ Network error: {e}")
        return False

def test_smtp_connection_detailed():
    """Detailed SMTP connection test"""
    print("\n🔧 Detailed SMTP Test")
    print("=" * 40)
    
    username = os.getenv('MAIL_USERNAME')
    password = os.getenv('MAIL_PASSWORD', '').replace(' ', '')  # Remove spaces
    
    try:
        print("Step 1: Creating SMTP connection...")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        
        print("Step 2: Setting debug level...")
        server.set_debuglevel(1)  # Enable debug output
        
        print("Step 3: Starting TLS...")
        server.starttls()
        
        print("Step 4: Attempting login...")
        server.login(username, password)
        
        print("✅ Login successful!")
        server.quit()
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ Authentication failed: {e}")
        print("\n🔧 Possible solutions:")
        print("1. Generate a NEW app password (delete old ones first)")
        print("2. Make sure 2FA is enabled")
        print("3. Try logging into Gmail in a browser first")
        print("4. Check if account is locked or has security alerts")
        return False
        
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def suggest_alternative_config():
    """Suggest alternative email configurations"""
    print("\n💡 Alternative Solutions")
    print("=" * 40)
    
    print("Option 1: Use Outlook/Hotmail SMTP")
    print("MAIL_SERVER=smtp-mail.outlook.com")
    print("MAIL_PORT=587")
    print("MAIL_USE_TLS=true")
    print()
    
    print("Option 2: Use a different Gmail account")
    print("- Create a new Gmail account specifically for this app")
    print("- Enable 2FA on the new account")
    print("- Generate app password for the new account")
    print()
    
    print("Option 3: Use SendGrid (Free tier available)")
    print("- Sign up at sendgrid.com")
    print("- Get API key")
    print("- Use SendGrid's SMTP or API")
    print()
    
    print("Option 4: Keep using MOCK_EMAIL=true for development")
    print("- This allows you to continue development")
    print("- Set up real email later for production")

def main():
    print("📧 Email Configuration Diagnostic Tool")
    print("=" * 50)
    
    # Step 1: Check account configuration
    if not check_gmail_account_status():
        print("\n❌ Fix account configuration first")
        return
    
    # Step 2: Test network connectivity
    if not test_network_connectivity():
        print("\n❌ Network connectivity issues detected")
        return
    
    # Step 3: Test SMTP connection
    if test_smtp_connection_detailed():
        print("\n🎉 Email configuration is working!")
        
        # Update .env to enable real email
        print("\nUpdating .env to enable real email sending...")
        with open('.env', 'r') as f:
            content = f.read()
        
        content = content.replace('MOCK_EMAIL=true', 'MOCK_EMAIL=false')
        
        with open('.env', 'w') as f:
            f.write(content)
            
        print("✅ MOCK_EMAIL set to false")
        print("🚀 Your Voice Messaging System can now send real emails!")
    else:
        print("\n❌ Email configuration failed")
        suggest_alternative_config()

if __name__ == "__main__":
    main()