#!/usr/bin/env python3
"""
SendGrid setup script - Free email service alternative
"""
import os
from dotenv import load_dotenv

def setup_sendgrid_config():
    """Setup SendGrid configuration"""
    print("📧 SendGrid Email Service Setup")
    print("=" * 40)
    print("SendGrid offers 100 free emails per day - perfect for development!")
    print()
    
    print("🔧 Setup Steps:")
    print("1. Go to https://sendgrid.com/")
    print("2. Sign up for free account")
    print("3. Verify your email")
    print("4. Go to Settings > API Keys")
    print("5. Create new API key with 'Mail Send' permissions")
    print("6. Copy the API key")
    print()
    
    print("📝 Update your .env file with:")
    print("# SendGrid Configuration")
    print("MAIL_SERVER=smtp.sendgrid.net")
    print("MAIL_PORT=587")
    print("MAIL_USE_TLS=true")
    print("MAIL_USERNAME=apikey")
    print("MAIL_PASSWORD=your-sendgrid-api-key")
    print("MAIL_DEFAULT_SENDER=your-verified-email@domain.com")
    print()
    
    print("✅ Benefits of SendGrid:")
    print("- 100 free emails per day")
    print("- No authentication issues")
    print("- Better deliverability")
    print("- Easy setup")

def configure_sendgrid_in_env():
    """Configure SendGrid in .env file"""
    try:
        with open('.env', 'r') as f:
            content = f.read()
        
        # Replace Outlook config with SendGrid template
        new_config = """# Email Configuration (SendGrid SMTP)
MAIL_SERVER=smtp.sendgrid.net
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USERNAME=apikey
MAIL_PASSWORD=your-sendgrid-api-key-here
MAIL_DEFAULT_SENDER=your-verified-email@domain.com"""
        
        # Find and replace email configuration section
        lines = content.split('\n')
        new_lines = []
        skip_email_config = False
        
        for line in lines:
            if line.startswith('# Email Configuration'):
                skip_email_config = True
                new_lines.extend(new_config.split('\n'))
                continue
            elif skip_email_config and (line.startswith('MAIL_') or line.strip() == ''):
                continue
            elif skip_email_config and not line.startswith('MAIL_') and line.strip() != '':
                skip_email_config = False
                new_lines.append(line)
            else:
                new_lines.append(line)
        
        with open('.env', 'w') as f:
            f.write('\n'.join(new_lines))
            
        print("✅ Updated .env with SendGrid configuration template")
        print("📝 Now update MAIL_PASSWORD with your SendGrid API key")
        
    except Exception as e:
        print(f"❌ Error updating .env: {e}")

if __name__ == "__main__":
    setup_sendgrid_config()
    print("\n" + "=" * 50)
    
    choice = input("Would you like me to update your .env file with SendGrid template? (y/n): ")
    if choice.lower() == 'y':
        configure_sendgrid_in_env()
    else:
        print("Manual setup - update .env file with SendGrid settings above")