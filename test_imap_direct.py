"""
Direct IMAP test to diagnose connection issues
"""
import imaplib
import os
from dotenv import load_dotenv

load_dotenv()

def test_imap_connection():
    """Test IMAP connection directly"""
    
    print("=" * 70)
    print("🔍 Testing IMAP Connection Directly")
    print("=" * 70)
    
    # Get credentials
    imap_server = os.environ.get('IMAP_SERVER', 'imap.gmail.com')
    imap_port = int(os.environ.get('IMAP_PORT', 993))
    email_address = os.environ.get('MAIL_USERNAME')
    email_password = os.environ.get('MAIL_PASSWORD')
    
    print(f"\n📧 Configuration:")
    print(f"   Server: {imap_server}")
    print(f"   Port: {imap_port}")
    print(f"   Email: {email_address}")
    print(f"   Password: {'*' * len(email_password) if email_password else 'NOT SET'}")
    
    if not email_address or not email_password:
        print("\n❌ Email credentials not configured!")
        return
    
    # Try to connect
    print(f"\n🔌 Connecting to {imap_server}:{imap_port}...")
    
    try:
        mail = imaplib.IMAP4_SSL(imap_server, imap_port)
        print("   ✅ SSL connection established")
        
        # Try to login
        print(f"\n🔐 Logging in as {email_address}...")
        mail.login(email_address, email_password)
        print("   ✅ Login successful!")
        
        # Select inbox
        print("\n📥 Selecting INBOX...")
        status, messages = mail.select('INBOX')
        print(f"   ✅ INBOX selected")
        print(f"   Total messages: {messages[0].decode()}")
        
        # Search for unread
        print("\n🔍 Searching for unread emails...")
        status, messages = mail.search(None, 'UNSEEN')
        email_ids = messages[0].split()
        print(f"   ✅ Found {len(email_ids)} unread emails")
        
        # Fetch first email if available
        if email_ids:
            print(f"\n📧 Fetching first unread email...")
            email_id = email_ids[0]
            status, msg_data = mail.fetch(email_id, '(RFC822)')
            
            if status == 'OK':
                print("   ✅ Email fetched successfully!")
                
                import email
                raw_email = msg_data[0][1]
                msg = email.message_from_bytes(raw_email)
                
                print(f"\n   From: {msg.get('From')}")
                print(f"   Subject: {msg.get('Subject')}")
                print(f"   Date: {msg.get('Date')}")
        
        # Logout
        mail.logout()
        print("\n✅ IMAP test completed successfully!")
        print("\n" + "=" * 70)
        print("🎉 IMAP is working correctly!")
        print("=" * 70)
        print("\n💡 You can now use the 'Check New Emails' button on dashboard")
        
    except imaplib.IMAP4.error as e:
        print(f"\n❌ IMAP Error: {e}")
        print("\n🔧 Troubleshooting:")
        print("   1. Enable IMAP in Gmail settings")
        print("   2. Make sure you're using App Password, not regular password")
        print("   3. Check if 2FA is enabled on your Google account")
        print("   4. Try generating a new App Password")
        
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_imap_connection()
