#!/usr/bin/env python3
"""
SendGrid Web API implementation - more reliable than SMTP
"""
import os
from dotenv import load_dotenv

load_dotenv()

def install_sendgrid():
    """Install SendGrid Python library"""
    print("📦 Installing SendGrid Python library...")
    os.system("pip install sendgrid")
    print("✅ SendGrid library installed")

def test_sendgrid_web_api():
    """Test SendGrid using Web API instead of SMTP"""
    try:
        from sendgrid import SendGridAPIClient
        from sendgrid.helpers.mail import Mail
        
        api_key = os.getenv('MAIL_PASSWORD')
        sender_email = os.getenv('MAIL_DEFAULT_SENDER')
        
        print("🧪 Testing SendGrid Web API")
        print("=" * 40)
        print(f"API Key: {'*' * len(api_key) if api_key else 'NOT SET'}")
        print(f"Sender: {sender_email}")
        
        # Create message
        message = Mail(
            from_email=sender_email,
            to_emails=sender_email,  # Send to yourself for testing
            subject='🎉 Voice Messaging System - SendGrid Web API Test',
            html_content=f'''
            <h2>🎉 SUCCESS! SendGrid Web API is working!</h2>
            <p>Your Voice Messaging System can now send emails using SendGrid Web API.</p>
            
            <h3>Configuration Details:</h3>
            <ul>
                <li>✅ Method: SendGrid Web API</li>
                <li>✅ Sender: {sender_email}</li>
                <li>✅ Authentication: API Key</li>
            </ul>
            
            <h3>Benefits:</h3>
            <ul>
                <li>• More reliable than SMTP</li>
                <li>• Better error handling</li>
                <li>• 100 free emails per day</li>
                <li>• Professional delivery</li>
            </ul>
            
            <p><strong>Your Voice Messaging System is ready for production!</strong></p>
            
            <hr>
            <p><em>Sent from Voice Messaging System via SendGrid Web API</em></p>
            '''
        )
        
        # Send email
        sg = SendGridAPIClient(api_key=api_key)
        response = sg.send(message)
        
        print(f"✅ SUCCESS! Email sent successfully!")
        print(f"📧 Status Code: {response.status_code}")
        print(f"📬 Check your inbox: {sender_email}")
        
        return True
        
    except ImportError:
        print("❌ SendGrid library not installed")
        print("Installing now...")
        install_sendgrid()
        print("Please run this script again")
        return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
        if "401" in str(e) or "Unauthorized" in str(e):
            print("\n🔧 API Key Issues:")
            print("1. Check if API key is correct")
            print("2. Make sure API key has 'Mail Send' permissions")
            print("3. Try creating a new API key")
            
        elif "403" in str(e) or "Forbidden" in str(e):
            print("\n🔧 Sender Email Issues:")
            print("1. Verify sender email in SendGrid dashboard")
            print("2. Go to Settings > Sender Authentication")
            print("3. Add and verify your email address")
            
        return False

def update_flask_app_for_web_api():
    """Update Flask app to use SendGrid Web API instead of SMTP"""
    print("\n🔧 Updating Flask app for SendGrid Web API...")
    
    # Create a new email utility
    email_util_content = '''"""
SendGrid Web API email utility
"""
import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from flask import current_app

def send_email_via_sendgrid(recipient_email, subject, content, sender_name="Voice Messaging System"):
    """Send email using SendGrid Web API"""
    try:
        api_key = os.getenv('MAIL_PASSWORD')
        sender_email = os.getenv('MAIL_DEFAULT_SENDER')
        
        if not api_key or not sender_email:
            raise Exception("SendGrid configuration missing")
        
        # Create message
        message = Mail(
            from_email=(sender_email, sender_name),
            to_emails=recipient_email,
            subject=subject,
            html_content=f"""
            <h3>Voice Message from {sender_name}</h3>
            <div style="background: #f5f5f5; padding: 20px; border-radius: 8px; margin: 20px 0;">
                <p style="font-size: 16px; line-height: 1.6;">{content}</p>
            </div>
            <hr>
            <p style="color: #666; font-size: 12px;">
                <em>Sent via Voice Messaging System</em>
            </p>
            """
        )
        
        # Send email
        sg = SendGridAPIClient(api_key=api_key)
        response = sg.send(message)
        
        current_app.logger.info(f"Email sent successfully to {recipient_email}")
        return True
        
    except Exception as e:
        current_app.logger.error(f"Failed to send email: {e}")
        return False
'''
    
    with open('utils/sendgrid_email.py', 'w') as f:
        f.write(email_util_content)
    
    print("✅ Created utils/sendgrid_email.py")
    
    # Update requirements.txt
    try:
        with open('requirements.txt', 'r') as f:
            requirements = f.read()
        
        if 'sendgrid' not in requirements:
            with open('requirements.txt', 'a') as f:
                f.write('\nsendgrid==6.10.0\n')
            print("✅ Added sendgrid to requirements.txt")
    except:
        print("⚠️  Please add 'sendgrid==6.10.0' to requirements.txt")

def main():
    print("🚀 SendGrid Web API Setup")
    print("=" * 50)
    
    # Test Web API
    if test_sendgrid_web_api():
        print("\n🎉 SendGrid Web API is working!")
        
        # Update Flask app
        update_flask_app_for_web_api()
        
        # Enable real email
        try:
            with open('.env', 'r') as f:
                content = f.read()
            
            content = content.replace('MOCK_EMAIL=true', 'MOCK_EMAIL=false')
            
            with open('.env', 'w') as f:
                f.write(content)
                
            print("✅ Enabled real email sending")
            
        except Exception as e:
            print(f"❌ Could not update .env: {e}")
        
        print("\n🎯 Next Steps:")
        print("1. Install SendGrid: pip install sendgrid")
        print("2. Update your Flask app to use utils/sendgrid_email.py")
        print("3. Restart your Flask app")
        print("4. Test sending messages!")
        
    else:
        print("\n❌ Please fix SendGrid configuration:")
        print("1. Verify your API key in SendGrid dashboard")
        print("2. Make sure sender email is verified")
        print("3. Check API key permissions (Mail Send)")

if __name__ == "__main__":
    main()