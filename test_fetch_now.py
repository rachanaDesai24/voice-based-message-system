"""Test email fetch and see actual error"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

# Login
print("Logging in...")
r = requests.post(
    f"{BASE_URL}/api/auth/login",
    json={"username": "testuser", "password": "TestPassword123!"},
    headers={"Content-Type": "application/json"}
)

if r.status_code == 200:
    print("✅ Login successful")
    cookies = r.cookies
    
    # Try to fetch emails
    print("\nFetching emails...")
    r = requests.post(
        f"{BASE_URL}/api/email/fetch-emails",
        headers={"Content-Type": "application/json"},
        cookies=cookies
    )
    
    print(f"\nStatus Code: {r.status_code}")
    print(f"Response:")
    print(json.dumps(r.json(), indent=2))
else:
    print(f"❌ Login failed: {r.status_code}")
    print(r.text)
