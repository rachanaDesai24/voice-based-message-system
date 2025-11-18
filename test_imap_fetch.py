"""
Test IMAP fetch with detailed error reporting
"""
import imaplib
import email
from email.header import decode_header
import os
from dotenv import load_dotenv

load_dotenv()

def test_imap_fetch():
    """Test fetching emails via IMAP"""
    
    print("=" * 70)
    print("📧 Testing IMAP Email Fetch")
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
    
    try:
        # Connect
        print(f"\n🔌 Connecting to {imap_server}:{imap_port}...")
        mail = imaplib.IMAP4_SSL(imap_server, imap_port)
        print("   ✅ Connected")
        
        # Login
        print(f"\n🔐 Logging in...")
        mail.login(email_address, email_password)
        print("   ✅ Logged in")
        
        # Select inbox
        print(f"\n📥 Selecting INBOX...")
        status, messages = mail.select('INBOX')
        total_messages = int(messages[0])
        print(f"   ✅ INBOX selected - Total messages: {total_messages}")
        
        # Search for unread
        print(f"\n🔍 Searching for unread emails...")
        status, messages = mail.search(None, 'UNSEEN')
        email_ids = messages[0].split()
        print(f"   ✅ Found {len(email_ids)} unread emails")
        
        if email_ids:
            # Fetch first 3 unread emails
            print(f"\n📧 Fetching first 3 unread emails...")
            for i, email_id in enumerate(email_ids[:3], 1):
                try:
                    status, msg_data = mail.fetch(email_id, '(RFC822)')
                    
                    if status == 'OK':
                        raw_email = msg_data[0][1]
                        msg = email.message_from_bytes(raw_email)
                        
                        # Get sender
                        sender = msg.get('From', 'Unknown')
                        
                        # Get subject
                        subject = msg.get('Subject', 'No Subject')
                        if subject:
                            decoded_parts = decode_header(subject)
                            subject = ""
                            for part, encoding in decoded_parts:
                                if isinstance(part, bytes):
                                    subject += part.decode(encoding or 'utf-8', errors='ignore')
                                else:
                                    subject += str(part)
                        
                        # Get body
                        body = ""
                        if msg.is_multipart():
                            for part in msg.walk():
                                if part.get_content_type() == "text/plain":
                                    try:
                                        body = part.get_payload(decode=True).decode()
                                        break
                                    except:
                                        pass
                        else:
                            try:
                                body = msg.get_payload(decode=True).decode()
                            except:
                                body = str(msg.get_payload())
                        
                        print(f"\n   Email {i}:")
                        print(f"      From: {sender}")
                        print(f"      Subject: {subject}")
                        print(f"      Body Preview: {body[:100]}...")
                        
                except Exception as e:
                    print(f"   ❌ Error fetching email {i}: {e}")
        else:
            print("\n   ℹ️  No unread emails to fetch")
        
        # Logout
        mail.logout()
        print("\n✅ Test completed successfully!")
        
    except imaplib.IMAP4.error as e:
        print(f"\n❌ IMAP Error: {e}")
        print("\n🔧 Troubleshooting:")
        print("   1. Enable IMAP in Gmail settings")
        print("   2. Use App Password, not regular password")
        print("   3. Check 2FA is enabled")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_imap_fetch()
