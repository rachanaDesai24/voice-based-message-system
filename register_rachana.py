"""Register Rachana user"""
import requests

BASE_URL = "http://127.0.0.1:5000"

# Register Rachana
print("Registering Rachana...")
r = requests.post(
    f"{BASE_URL}/api/auth/register",
    json={
        "username": "Rachana",
        "email": "rd8564466@gmail.com",
        "password": "Rachana@123"
    }
)

print(f"Status: {r.status_code}")
print(f"Response: {r.json()}")

if r.status_code == 201:
    print("\n✅ Rachana registered successfully!")
    print("\nNow try logging in on the dashboard:")
    print("Username: Rachana")
    print("Password: Rachana@123")
elif "already exists" in r.text.lower():
    print("\n✅ Rachana already exists!")
    print("\nYou can login with:")
    print("Username: Rachana")
    print("Password: Rachana@123")
