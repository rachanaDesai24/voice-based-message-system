#!/usr/bin/env python3
"""
Test script to verify Voice Messaging System functionality
"""

import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_registration():
    """Test user registration"""
    print("🧪 Testing user registration...")
    
    response = requests.post(f"{BASE_URL}/api/auth/register", json={
        "username": "testuser123",
        "email": "testuser123@example.com",
        "password": "testpassword123"
    })
    
    if response.status_code == 201:
        print("✅ Registration successful!")
        return True
    else:
        print(f"❌ Registration failed: {response.json()}")
        return False

def test_login():
    """Test user login"""
    print("🧪 Testing user login...")
    
    response = requests.post(f"{BASE_URL}/api/auth/login", json={
        "username": "testuser123",
        "password": "testpassword123"
    })
    
    if response.status_code == 200:
        data = response.json()
        print("✅ Login successful!")
        return data.get('session_token')
    else:
        print(f"❌ Login failed: {response.json()}")
        return None

def test_save_draft(session_token):
    """Test saving message as draft"""
    print("🧪 Testing save draft...")
    
    headers = {
        "Authorization": f"Bearer {session_token}",
        "Content-Type": "application/json"
    }
    
    response = requests.post(f"{BASE_URL}/api/messages/", 
        headers=headers,
        json={
            "content": "This is a test draft message",
            "subject": "Test Draft",
            "recipient_email": "test@example.com"
        })
    
    if response.status_code == 201:
        print("✅ Draft saved successfully!")
        return response.json()
    else:
        print(f"❌ Draft save failed: {response.json()}")
        return None

def test_send_message(session_token):
    """Test sending message"""
    print("🧪 Testing message sending...")
    
    headers = {
        "Authorization": f"Bearer {session_token}",
        "Content-Type": "application/json"
    }
    
    response = requests.post(f"{BASE_URL}/api/messages/send", 
        headers=headers,
        json={
            "content": "This is a test message sent via API",
            "subject": "Test Message",
            "recipient_email": "recipient@example.com"
        })
    
    if response.status_code == 200:
        print("✅ Message sent successfully!")
        return True
    else:
        print(f"❌ Message send failed: {response.json()}")
        return False

def test_get_messages(session_token):
    """Test getting messages"""
    print("🧪 Testing get messages...")
    
    headers = {
        "Authorization": f"Bearer {session_token}"
    }
    
    response = requests.get(f"{BASE_URL}/api/messages/", headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Retrieved {len(data['messages'])} messages!")
        return data
    else:
        print(f"❌ Get messages failed: {response.json()}")
        return None

def main():
    print("🚀 Testing Voice Messaging System Functionality\n")
    
    # Test registration (might fail if user exists)
    test_registration()
    
    # Test login
    session_token = test_login()
    if not session_token:
        print("❌ Cannot continue without login")
        return
    
    print(f"🔑 Session token: {session_token[:20]}...")
    
    # Test save draft
    draft_result = test_save_draft(session_token)
    
    # Test send message
    send_result = test_send_message(session_token)
    
    # Test get messages
    messages_result = test_get_messages(session_token)
    
    print("\n📊 Test Summary:")
    print(f"✅ Login: Working")
    print(f"{'✅' if draft_result else '❌'} Save Draft: {'Working' if draft_result else 'Failed'}")
    print(f"{'✅' if send_result else '❌'} Send Message: {'Working' if send_result else 'Failed'}")
    print(f"{'✅' if messages_result else '❌'} Get Messages: {'Working' if messages_result else 'Failed'}")

if __name__ == "__main__":
    main()