#!/usr/bin/env python3
"""
SendGrid diagnostic script
"""
import smtplib
import ssl
import socket
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv

load_dotenv()

def test_network_connectivity():
    """Test network connectivity to SendGrid"""
    print("🌐 Network Connectivity Test")
    print("=" * 40)
    
    try:
        # Test DNS resolution
        sendgrid_ip = socket.gethostbyname('smtp.sendgrid.net')
        print(f"✅ DNS Resolution: smtp.sendgrid.net -> {sendgrid_ip}")
        
        # Test port connectivity
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(10)
        result = sock.connect_ex(('smtp.sendgrid.net', 587))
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

def test_sendgrid_detailed():
    """Detailed SendGrid test with debug output"""
    print("\n🔧 Detailed SendGrid Test")
    print("=" * 40)
    
    api_key = os.getenv('MAIL_PASSWORD')
    sender_email = os.getenv('MAIL_DEFAULT_SENDER')
    
    try:
        print("Step 1: Creating SMTP connection...")
        server = smtplib.SMTP('smtp.sendgrid.net', 587, timeout=30)
        
        print("Step 2: Setting debug level...")
        server.set_debuglevel(1)
        
        print("Step 3: Starting TLS...")
        server.starttls()
        
        print("Step 4: Attempting login...")
        server.login('apikey', api_key)
        
        print("Step 5: Creating test message...")
        msg = MIMEText("SendGrid test from Voice Messaging System")
        msg['Subject'] = 'SendGrid Test'
        msg['From'] = sender_email
        msg['To'] = sender_email
        
        print("Step 6: Sending email...")
        server.send_message(msg)
        
        print("Step 7: Closing connection...")
        server.quit()
        
        print("✅ SUCCESS! SendGrid is working!")
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ Authentication error: {e}")
        print("Check if your API key is correct and has Mail Send permissions")
        return False
        
    except smtplib.SMTPRecipientsRefused as e:
        print(f"❌ Recipient refused: {e}")
        print("Make sure your sender email is verified in SendGrid")
        return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def check_sender_verification():
    """Check if sender email needs verification"""
    print("\n📧 Sender Email Verification")
    print("=" * 40)
    
    sender_email = os.getenv('MAIL_DEFAULT_SENDER')
    print(f"Sender email: {sender_email}")
    
    if sender_email == "ojasshinde900@gmail.com":
        print("⚠️  Using Gmail address as sender")
        print("📝 For SendGrid, you should:")
        print("1. Verify this email in SendGrid dashboard")
        print("2. Or use a domain you own")
        print("3. Go to Settings > Sender Authentication > Verify a Single Sender")

def suggest_alternatives():
    """Suggest alternative approaches"""
    print("\n💡 Alternative Solutions")
    print("=" * 40)
    
    print("Option 1: Use SendGrid Web API (instead of SMTP)")
    print("- More reliable than SMTP")
    print("- Better error handling")
    print("- Install: pip install sendgrid")
    
    print("\nOption 2: Continue with Mock Email")
    print("- Keep MOCK_EMAIL=true for development")
    print("- Set up real email later for production")
    
    print("\nOption 3: Try different SMTP settings")
    print("- Use port 465 with SSL instead of 587 with TLS")

def main():
    print("🔍 SendGrid Diagnostic Tool")
    print("=" * 50)
    
    # Test network connectivity
    if not test_network_connectivity():
        print("\n❌ Network issues detected")
        return
    
    # Check sender verification
    check_sender_verification()
    
    # Test SendGrid connection
    if test_sendgrid_detailed():
        print("\n🎉 SendGrid is working perfectly!")
        
        # Enable real email
        try:
            with open('.env', 'r') as f:
                content = f.read()
            
            content = content.replace('MOCK_EMAIL=true', 'MOCK_EMAIL=false')
            
            with open('.env', 'w') as f:
                f.write(content)
                
            print("✅ Enabled real email sending (MOCK_EMAIL=false)")
            print("🚀 Your Voice Messaging System can now send real emails!")
            
        except Exception as e:
            print(f"❌ Could not update .env: {e}")
    else:
        print("\n❌ SendGrid configuration issues detected")
        suggest_alternatives()

if __name__ == "__main__":
    main()