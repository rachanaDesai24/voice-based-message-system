"""
Complete test script for dashboard with all message types
"""
import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000"

def test_complete_dashboard():
    """Test complete dashboard with draft, sent, and received messages"""
    
    print("=" * 70)
    print("🧪 Complete Dashboard Test - All Message Types")
    print("=" * 70)
    
    # Step 1: Register/Login
    print("\n1️⃣ Setting up user account...")
    
    register_data = {
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "TestPassword123!"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=register_data,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 201:
        print("   ✅ User registered successfully")
    elif "already exists" in response.text.lower():
        print("   ℹ️  User already exists")
    
    # Login
    login_data = {
        "username": "testuser",
        "password": "TestPassword123!"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json=login_data,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        print("   ✅ Login successful")
        session_cookie = response.cookies
    else:
        print(f"   ❌ Login failed: {response.text}")
        return
    
    # Step 2: Create a draft message
    print("\n2️⃣ Creating draft message...")
    
    draft_data = {
        "recipient_email": "future@example.com",
        "subject": "Draft Message",
        "content": "This is a draft message that hasn't been sent yet."
    }
    
    response = requests.post(
        f"{BASE_URL}/api/messages/",
        json=draft_data,
        headers={"Content-Type": "application/json"},
        cookies=session_cookie
    )
    
    if response.status_code == 201:
        print("   ✅ Draft message created")
    else:
        print(f"   ⚠️  Draft creation: {response.status_code}")
    
    # Step 3: Send a message (creates sent message)
    print("\n3️⃣ Sending email message...")
    
    email_data = {
        "recipient_email": "recipient@example.com",
        "subject": "Test Sent Message",
        "content": "This is a test message that will be sent via email and saved as SENT type."
    }
    
    response = requests.post(
        f"{BASE_URL}/api/messages/send-email",
        json=email_data,
        headers={"Content-Type": "application/json"},
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        print("   ✅ Email sent and saved as SENT message")
    else:
        print(f"   ⚠️  Email sending: {response.status_code}")
    
    # Step 4: Create received messages
    print("\n4️⃣ Creating received messages...")
    
    received_messages = [
        {
            "sender_email": "john@example.com",
            "subject": "Meeting Reminder",
            "content": "Don't forget about our meeting tomorrow at 10 AM!"
        },
        {
            "sender_email": "sarah@company.com",
            "subject": "Project Update",
            "content": "The project is on track. Phase 1 completed successfully."
        },
        {
            "sender_email": "mike@email.com",
            "subject": "Quick Question",
            "content": "Do you have time for a quick call this afternoon?"
        }
    ]
    
    for msg in received_messages:
        response = requests.post(
            f"{BASE_URL}/api/messages/receive-message",
            json=msg,
            headers={"Content-Type": "application/json"},
            cookies=session_cookie
        )
        
        if response.status_code == 201:
            print(f"   ✅ Received: {msg['subject']}")
        else:
            print(f"   ⚠️  Failed: {msg['subject']}")
    
    # Step 5: Verify all message counts
    print("\n5️⃣ Checking message counts...")
    time.sleep(1)  # Give database a moment
    
    counts = {}
    for msg_type in ['draft', 'sent', 'received']:
        response = requests.get(
            f"{BASE_URL}/api/messages/?type={msg_type}&per_page=100",
            cookies=session_cookie
        )
        
        if response.status_code == 200:
            data = response.json()
            count = data['pagination']['total']
            counts[msg_type] = count
            print(f"   {msg_type.upper()}: {count} messages")
        else:
            print(f"   ❌ Failed to get {msg_type} messages")
    
    # Step 6: Display recent messages
    print("\n6️⃣ Recent messages (all types)...")
    
    response = requests.get(
        f"{BASE_URL}/api/messages/?type=all&per_page=5",
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        data = response.json()
        messages = data['messages']
        
        for i, msg in enumerate(messages[:5], 1):
            print(f"\n   Message {i}:")
            print(f"      Type: {msg['message_type'].upper()}")
            print(f"      Subject: {msg['subject'] or 'No subject'}")
            if msg['recipient_email']:
                print(f"      To/From: {msg['recipient_email']}")
            print(f"      Preview: {msg['content'][:50]}...")
    
    # Final summary
    print("\n" + "=" * 70)
    print("✅ DASHBOARD TEST COMPLETE!")
    print("=" * 70)
    print("\n📊 Your Dashboard Now Shows:")
    print(f"   • {counts.get('draft', 0)} Draft Messages (Yellow)")
    print(f"   • {counts.get('sent', 0)} Sent Messages (Green)")
    print(f"   • {counts.get('received', 0)} Received Messages (Blue)")
    print("\n🌐 Visit your dashboard:")
    print("   http://127.0.0.1:5000/dashboard")
    print("\n📥 Or check your inbox:")
    print("   http://127.0.0.1:5000/inbox")
    print("=" * 70)

if __name__ == "__main__":
    try:
        test_complete_dashboard()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server.")
        print("Make sure the Flask app is running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
