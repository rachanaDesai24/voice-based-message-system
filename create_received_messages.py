"""
Script to create demo received messages for testing dashboard
"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def create_received_messages():
    """Create demo received messages"""
    
    print("=" * 70)
    print("📥 Creating Demo Received Messages")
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
        print("   ⚠️  User doesn't exist. Please register first or run test_dashboard_messages.py")
        return
    
    print("   ✅ Login successful")
    session_cookie = response.cookies
    
    # Step 2: Create individual received messages
    print("\n2️⃣ Creating received messages...")
    
    demo_messages = [
        {
            "sender_email": "john.doe@example.com",
            "subject": "Meeting Reminder",
            "content": "Hi! Just a reminder about our meeting tomorrow at 10 AM. Looking forward to discussing the project details with you."
        },
        {
            "sender_email": "sarah.smith@company.com",
            "subject": "Project Update",
            "content": "The project is progressing well. We've completed phase 1 and are moving into phase 2. Please review the attached documents when you get a chance."
        },
        {
            "sender_email": "mike.johnson@email.com",
            "subject": "Voice Message",
            "content": "Hey! I tried calling but you didn't pick up. Just wanted to let you know that the presentation went great. The client loved our proposal!"
        },
        {
            "sender_email": "emma.wilson@domain.com",
            "subject": "Quick Question",
            "content": "Do you have a moment to discuss the budget for next quarter? I have some ideas I'd like to run by you."
        },
        {
            "sender_email": "alex.brown@mail.com",
            "subject": "Thank You",
            "content": "Thank you so much for your help with the project. Your insights were invaluable and really helped us move forward."
        }
    ]
    
    created_count = 0
    for i, msg_data in enumerate(demo_messages, 1):
        response = requests.post(
            f"{BASE_URL}/api/messages/receive-message",
            json=msg_data,
            headers={"Content-Type": "application/json"},
            cookies=session_cookie
        )
        
        if response.status_code == 201:
            result = response.json()
            print(f"   ✅ Message {i}: {msg_data['subject']}")
            print(f"      From: {msg_data['sender_email']}")
            created_count += 1
        else:
            print(f"   ❌ Failed to create message {i}: {response.text}")
    
    # Step 3: Verify received messages
    print(f"\n3️⃣ Verifying received messages...")
    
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
                print(f"        {msg['content'][:60]}...")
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
    print(f"\n📊 Created {created_count} received messages")
    print("\n🌐 Visit your dashboard to see them:")
    print("   http://127.0.0.1:5000/dashboard")
    print("\n📥 Or check inbox and filter by 'Received':")
    print("   http://127.0.0.1:5000/inbox")
    print("=" * 70)

if __name__ == "__main__":
    try:
        create_received_messages()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server.")
        print("Make sure the Flask app is running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Script failed with error: {e}")
        import traceback
        traceback.print_exc()
