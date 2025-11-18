"""Quick diagnostic for received message count"""
import requests

BASE_URL = "http://127.0.0.1:5000"

# Login
r = requests.post(f"{BASE_URL}/api/auth/login", 
                  json={"username":"testuser","password":"TestPassword123!"})
cookies = r.cookies

# Check received count
r = requests.get(f"{BASE_URL}/api/messages/?type=received", cookies=cookies)
data = r.json()

print(f"Total Received: {data['pagination']['total']}")
print(f"Messages: {len(data['messages'])}")

for msg in data['messages']:
    print(f"  - {msg['message_type']}: {msg['subject']}")
