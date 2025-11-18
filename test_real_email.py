"""
Test script to verify real email sending functionality
"""
import requests
import json

# Configuration
BASE_URL = "http://127.0.0.1:5000"
TEST_EMAIL = "rd8564466@gmail.com"  # Change this to your test recipient email

def test_email_sending():
    """Test the email sending functionality"""
    
    print("=" * 60)
    print("🧪 Testing Real Email Sending")
    print("=" * 60)
    
    # Step 1: Register a test user
    print("\n1️⃣ Registering test user...")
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
        print("✅ User registered successfully")
    elif response.status_code == 400 and "already exists" in response.text.lower():
        print("ℹ️  User already exists, proceeding with login...")
    else:
        print(f"❌ Registration failed: {response.text}")
        return
    
    # Step 2: Login
    print("\n2️⃣ Logging in...")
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
        print("✅ Login successful")
        # Get session cookie
        session_cookie = response.cookies
    else:
        print(f"❌ Login failed: {response.text}")
        return
    
    # Step 3: Send email using /send-email endpoint
    print("\n3️⃣ Sending real email...")
    email_data = {
        "recipient_email": TEST_EMAIL,
        "subject": "Test Voice Message",
        "content": "This is a test voice message sent from the Voice Messaging System. If you receive this, the email functionality is working correctly!"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/messages/send-email",
        json=email_data,
        headers={"Content-Type": "application/json"},
        cookies=session_cookie
    )
    
    print(f"\nResponse Status: {response.status_code}")
    print(f"Response Body: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        print("\n✅ EMAIL SENT SUCCESSFULLY!")
        print(f"📧 Check your inbox at: {TEST_EMAIL}")
        print("=" * 60)
    else:
        print("\n❌ EMAIL SENDING FAILED!")
        print("=" * 60)
        error_data = response.json()
        if 'error' in error_data:
            print(f"Error Code: {error_data['error'].get('code')}")
            print(f"Error Message: {error_data['error'].get('message')}")
            if 'suggestions' in error_data['error']:
                print("\nSuggestions:")
                for suggestion in error_data['error']['suggestions']:
                    print(f"  • {suggestion}")

if __name__ == "__main__":
    try:
        test_email_sending()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server.")
        print("Make sure the Flask app is running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
