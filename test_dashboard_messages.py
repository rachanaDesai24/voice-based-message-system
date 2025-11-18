"""
Test script to verify dashboard message display functionality
"""
import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000"

def test_dashboard_messages():
    """Test the complete message flow from sending to dashboard display"""
    
    print("=" * 70)
    print("🧪 Testing Dashboard Message Display")
    print("=" * 70)
    
    # Step 1: Register/Login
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
        # Try to register
        print("   User doesn't exist, registering...")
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
            print("   ✅ User registered")
            # Login again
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
    
    # Step 2: Check initial message counts
    print("\n2️⃣ Checking initial message counts...")
    
    for msg_type in ['draft', 'sent', 'received']:
        response = requests.get(
            f"{BASE_URL}/api/messages/?type={msg_type}&per_page=100",
            cookies=session_cookie
        )
        if response.status_code == 200:
            data = response.json()
            count = data['pagination']['total']
            print(f"   {msg_type.upper()}: {count} messages")
        else:
            print(f"   ❌ Failed to get {msg_type} messages")
    
    # Step 3: Send a test message
    print("\n3️⃣ Sending test message...")
    email_data = {
        "recipient_email": "test@example.com",
        "subject": f"Test Message {int(time.time())}",
        "content": "This is a test message to verify dashboard display functionality."
    }
    
    response = requests.post(
        f"{BASE_URL}/api/messages/send-email",
        json=email_data,
        headers={"Content-Type": "application/json"},
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"   ✅ Message sent successfully!")
        print(f"   Message ID: {result['data']['message_id']}")
        print(f"   Recipient: {result['data']['recipient']}")
        message_id = result['data']['message_id']
    else:
        print(f"   ❌ Failed to send message: {response.text}")
        return
    
    # Step 4: Verify message appears in sent messages
    print("\n4️⃣ Verifying message in sent messages...")
    time.sleep(1)  # Give database a moment
    
    response = requests.get(
        f"{BASE_URL}/api/messages/?type=sent&per_page=10",
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        data = response.json()
        messages = data['messages']
        sent_count = data['pagination']['total']
        
        print(f"   ✅ Found {sent_count} sent messages")
        
        # Find our message
        our_message = None
        for msg in messages:
            if msg['id'] == message_id:
                our_message = msg
                break
        
        if our_message:
            print(f"   ✅ Our message found in sent messages!")
            print(f"      Subject: {our_message['subject']}")
            print(f"      Recipient: {our_message['recipient_email']}")
            print(f"      Type: {our_message['message_type']}")
            print(f"      Sent at: {our_message['sent_at']}")
        else:
            print(f"   ⚠️  Message not found in sent messages list")
    else:
        print(f"   ❌ Failed to get sent messages: {response.text}")
    
    # Step 5: Check all messages
    print("\n5️⃣ Checking all messages...")
    
    response = requests.get(
        f"{BASE_URL}/api/messages/?type=all&per_page=5",
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        data = response.json()
        messages = data['messages']
        print(f"   ✅ Retrieved {len(messages)} recent messages")
        
        for i, msg in enumerate(messages[:3], 1):
            print(f"\n   Message {i}:")
            print(f"      ID: {msg['id']}")
            print(f"      Type: {msg['message_type']}")
            print(f"      Subject: {msg['subject'] or 'No subject'}")
            print(f"      Recipient: {msg['recipient_email'] or 'N/A'}")
    else:
        print(f"   ❌ Failed to get all messages: {response.text}")
    
    # Step 6: Final counts
    print("\n6️⃣ Final message counts:")
    
    for msg_type in ['draft', 'sent', 'received']:
        response = requests.get(
            f"{BASE_URL}/api/messages/?type={msg_type}&per_page=100",
            cookies=session_cookie
        )
        if response.status_code == 200:
            data = response.json()
            count = data['pagination']['total']
            print(f"   {msg_type.upper()}: {count} messages")
    
    print("\n" + "=" * 70)
    print("✅ TEST COMPLETE!")
    print("=" * 70)
    print("\n📊 Dashboard should now show:")
    print("   • Updated sent message count")
    print("   • Recent messages in activity feed")
    print("   • Messages visible in inbox when filtered by 'Sent'")
    print("\n🌐 Visit: http://127.0.0.1:5000/dashboard")
    print("=" * 70)

if __name__ == "__main__":
    try:
        test_dashboard_messages()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server.")
        print("Make sure the Flask app is running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
