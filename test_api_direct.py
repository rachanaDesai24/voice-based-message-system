"""Test the API directly to see the error"""
import requests

BASE_URL = "http://127.0.0.1:5000"

# First, let's check if we need to login as Rachana
print("Testing with Rachana account...")

# Try to login
r = requests.post(
    f"{BASE_URL}/api/auth/login",
    json={"username": "Rachana", "password": "Rachana@123"}
)

print(f"Login Status: {r.status_code}")

if r.status_code == 200:
    print("✅ Login successful")
    cookies = r.cookies
    
    # Try to fetch emails
    print("\nTrying to fetch emails...")
    r = requests.post(
        f"{BASE_URL}/api/email/fetch-emails",
        headers={"Content-Type": "application/json"},
        cookies=cookies
    )
    
    print(f"Fetch Status: {r.status_code}")
    print(f"Response Headers: {r.headers}")
    print(f"Response Text: {r.text}")
    
    try:
        print(f"Response JSON: {r.json()}")
    except:
        print("Could not parse as JSON")
else:
    print(f"Login failed: {r.text}")
    print("\nTrying with testuser...")
    
    r = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={"username": "testuser", "password": "TestPassword123!"}
    )
    
    if r.status_code == 200:
        print("✅ Login successful with testuser")
        cookies = r.cookies
        
        print("\nTrying to fetch emails...")
        r = requests.post(
            f"{BASE_URL}/api/email/fetch-emails",
            headers={"Content-Type": "application/json"},
            cookies=cookies
        )
        
        print(f"Fetch Status: {r.status_code}")
        print(f"Response Text: {r.text[:500]}")
