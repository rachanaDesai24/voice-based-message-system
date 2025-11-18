"""
Script to create demo received messages for testing dashboard display
"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def create_demo_messages():
    """Create demo received messages"""
    
    print("=" * 70)
    print("📨 Creating Demo Received Messages")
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
        print("   ⚠️  User doesn't exist. Please register first.")
        print("   Run: python test_dashboard_messages.py")
        return
    
    print("   ✅ Login successful")
    session_cookie = response.cookies
    
    # Step 2: Create demo received messages
    print("\n2️⃣ Creating demo received messages...")
    
    demo_messages = [
        {
            "subject": "Welcome to Voice Messaging!",
            "content": "Hello! This is a demo received message. In a real scenario, this would be sent by another user or received via email."
        },
        {
            "subject": "Test Voice Message",
            "content": "This is another demo received message to test the inbox functionality."
        },
        {
            "subject": "Important Update",
            "content": "Demo message: Your voice messaging system is working correctly!"
        }
    ]
    
    created_count = 0
    for i, msg_data in enumerate(demo_messages, 1):
        response = requests.post(
            f"{BASE_URL}/api/messages/demo-received",
            json=msg_data,
            headers={"Content-Type": "application/json"},
            cookies=session_cookie
        )
        
        if response.status_code == 201:
            result = response.json()
            print(f"   ✅ Demo message {i} created (ID: {result['data']['id']})")
            created_count += 1
        else:
            print(f"   ❌ Failed to create demo message {i}: {response.text}")
    
    # Step 3: Verify received messages
    print(f"\n3️⃣ Verifying received messages...")
    
    response = requests.get(
        f"{BASE_URL}/api/messages/?type=received&per_page=10",
        cookies=session_cookie
    )
    
    if response.status_code == 200:
        data = response.json()
        received_count = data['pagination']['total']
        messages = data['messages']
        
        print(f"   ✅ Total received messages: {received_count}")
        
        if messages:
            print(f"\n   Recent received messages:")
            for msg in messages[:5]:
                print(f"      • {msg['subject']} (ID: {msg['id']})")
    else:
        print(f"   ❌ Failed to get received messages: {response.text}")
    
    # Step 4: Check all message counts
    print(f"\n4️⃣ Final message counts:")
    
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
    print("✅ DEMO MESSAGES CREATED!")
    print("=" * 70)
    print(f"\n📊 Created {created_count} demo received messages")
    print("\n🌐 Now visit your dashboard:")
    print("   http://127.0.0.1:5000/dashboard")
    print("\n   You should see:")
    print("   • Received Messages count updated")
    print("   • Messages in Recent Activity")
    print("   • Messages in Inbox when filtered by 'Received'")
    print("=" * 70)

if __name__ == "__main__":
    try:
        create_demo_messages()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server.")
        print("Make sure the Flask app is running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Script failed with error: {e}")
        import traceback
        traceback.print_exc()
