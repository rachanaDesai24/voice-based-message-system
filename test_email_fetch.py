"""
Test script to fetch real incoming emails
"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_email_fetch():
    """Test fetching real emails from inbox"""
    
    print("=" * 70)
    print("📧 Testing Real Email Fetching")
    print("=" * 70)
    
    # Step 1: Login
    print("\n1️⃣ Logging in...")
    login_data = {
        "username": "testuser",
        "password": "TestPassword123!"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json=login_data,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code != 200:
        print("   ❌ Login failed. Please run test_complete_dashboard.py first")
        return
    
    print("   ✅ Login successful")
    session_cookie = response.cookies
    
    # Step 2: Check for new emails (count only)
    print("\n2️⃣ Checking for new emails...")
    
    response = requests.get(
        f"{BASE_URL}/api/email/check-new-emails",
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        result = response.json()
        unread_count = result['data']['unread_count']
        print(f"   ✅ Found {unread_count} unread emails in inbox")
    else:
        print(f"   ⚠️  Could not check emails: {response.status_code}")
        if response.status_code == 400:
            print("   ℹ️  Email credentials may not be configured")
    
    # Step 3: Fetch and import emails
    print("\n3️⃣ Fetching emails and creating received messages...")
    
    response = requests.post(
        f"{BASE_URL}/api/email/fetch-emails",
        headers={"Content-Type": "application/json"},
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        result = response.json()
        count = result['data']['count']
        emails = result['data']['emails']
        
        print(f"   ✅ Successfully imported {count} emails!")
        
        if count > 0:
            print(f"\n   Imported emails:")
            for i, email_data in enumerate(emails, 1):
                print(f"\n   Email {i}:")
                print(f"      From: {email_data['sender']}")
                print(f"      Subject: {email_data['subject']}")
                print(f"      Preview: {email_data['preview']}")
        else:
            print("\n   ℹ️  No new emails to import")
    else:
        result = response.json()
        print(f"   ❌ Failed to fetch emails")
        print(f"   Error: {result.get('error', {}).get('message', 'Unknown error')}")
        
        if 'suggestions' in result.get('error', {}):
            print("\n   Suggestions:")
            for suggestion in result['error']['suggestions']:
                print(f"      • {suggestion}")
    
    # Step 4: Verify received messages
    print("\n4️⃣ Checking received messages count...")
    
    response = requests.get(
        f"{BASE_URL}/api/messages/?type=received&per_page=100",
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        data = response.json()
        total_received = data['pagination']['total']
        print(f"   ✅ Total received messages: {total_received}")
        
        if total_received > 0:
            print(f"\n   Recent received messages:")
            for msg in data['messages'][:5]:
                print(f"      • {msg['subject']}")
    
    print("\n" + "=" * 70)
    print("✅ EMAIL FETCH TEST COMPLETE!")
    print("=" * 70)
    print("\n📊 Next Steps:")
    print("   1. Visit http://127.0.0.1:5000/dashboard")
    print("   2. Click 'Check New Emails' button")
    print("   3. View received messages in inbox")
    print("\n💡 Tips:")
    print("   • Send an email to Voicesystem2025@gmail.com")
    print("   • Then click 'Check New Emails' on dashboard")
    print("   • The reply will appear as a received message")
    print("=" * 70)

if __name__ == "__main__":
    try:
        test_email_fetch()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server.")
        print("Make sure the Flask app is running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
