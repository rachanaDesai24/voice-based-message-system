import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

def test_email_connection():
    """Test email connection and configuration"""
    try:
        # Get email configuration
        mail_server = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
        mail_port = int(os.getenv('MAIL_PORT', 587))
        mail_username = os.getenv('MAIL_USERNAME')
        mail_password = os.getenv('MAIL_PASSWORD')
        
        print(f"Testing email connection...")
        print(f"Server: {mail_server}:{mail_port}")
        print(f"Username: {mail_username}")
        print(f"Password: {'*' * len(mail_password) if mail_password else 'Not set'}")
        
        if not mail_username or not mail_password:
            print("❌ Email credentials not configured")
            return False
        
        # Test SMTP connection
        server = smtplib.SMTP(mail_server, mail_port)
        server.starttls()
        server.login(mail_username, mail_password)
        server.quit()
        
        print("✅ Email connection successful!")
        return True
        
    except Exception as e:
        print(f"❌ Email connection failed: {e}")
        return False

def send_test_email(to_email):
    """Send a test email"""
    try:
        mail_server = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
        mail_port = int(os.getenv('MAIL_PORT', 587))
        mail_username = os.getenv('MAIL_USERNAME')
        mail_password = os.getenv('MAIL_PASSWORD')
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = mail_username
        msg['To'] = to_email
        msg['Subject'] = "Test Email from Voice Messaging System"
        
        body = """
This is a test email from your Voice Messaging System.

If you received this email, your email configuration is working correctly!

Best regards,
Voice Messaging System
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email
        server = smtplib.SMTP(mail_server, mail_port)
        server.starttls()
        server.login(mail_username, mail_password)
        text = msg.as_string()
        server.sendmail(mail_username, to_email, text)
        server.quit()
        
        print(f"✅ Test email sent successfully to {to_email}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to send test email: {e}")
        return False

if __name__ == "__main__":
    # Test email configuration
    if test_email_connection():
        test_email = input("Enter email address to send test email (or press Enter to skip): ")
        if test_email:
            send_test_email(test_email)
    else:
        print("\n🔧 To fix Gmail issues:")
        print("1. Make sure 2-Factor Authentication is enabled on your Gmail account")
        print("2. Generate an App Password: https://myaccount.google.com/apppasswords")
        print("3. Use the 16-character app password (without spaces) in MAIL_PASSWORD")
        print("4. Make sure 'Less secure app access' is disabled (use App Password instead)")