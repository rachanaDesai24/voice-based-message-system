# 📨 Received Messages - Complete Guide

## Understanding Received Messages

### Current Implementation

Your Voice Messaging System now supports **three types of messages**:

1. **DRAFT** - Messages saved but not sent
2. **SENT** - Messages you sent to others (via email or internal)
3. **RECEIVED** - Messages you received from others

## How Received Messages Work

### Option 1: Internal Messaging (Implemented ✅)
Users can send messages to other registered users within the app.

**How it works:**
- User A sends message to User B's email
- System checks if User B is registered
- Creates SENT message for User A
- Creates RECEIVED message for User B
- Both users see the message in their respective inboxes

### Option 2: Demo Messages (For Testing ✅)
Create demo received messages to test the dashboard display.

### Option 3: Email Receiving (Not Implemented Yet ⏳)
Receive actual emails from external sources via IMAP or webhooks.

## New API Endpoints

### 1. Send Internal Message
```
POST /api/messages/send-internal
Authorization: Bearer <token>
Content-Type: application/json

{
  "recipient_email": "user@example.com",
  "subject": "Hello",
  "content": "This is an internal message"
}

Response (200):
{
  "success": true,
  "message": "Internal message sent successfully",
  "data": {
    "sent_message_id": 123,
    "received_message_id": 124,
    "recipient": "user@example.com",
    "recipient_username": "username",
    "subject": "Hello"
  }
}
```

**What happens:**
- Creates SENT message for sender
- Creates RECEIVED message for recipient
- Both messages linked by content and timestamp

### 2. Create Demo Received Message
```
POST /api/messages/demo-received
Authorization: Bearer <token>
Content-Type: application/json

{
  "subject": "Demo Message",
  "content": "This is a demo received message"
}

Response (201):
{
  "success": true,
  "message": "Demo received message created",
  "data": {
    "id": 125,
    "message_type": "received",
    "subject": "Demo Message",
    "content": "This is a demo received message",
    ...
  }
}
```

## Testing Received Messages

### Method 1: Create Demo Messages (Easiest)

Run this script to create demo received messages:

```bash
python create_demo_messages.py
```

This will:
1. Login as testuser
2. Create 3 demo received messages
3. Display the received message count
4. Show you where to view them

### Method 2: Send Internal Messages

**Step 1: Create two users**
```bash
# User 1
curl -X POST http://127.0.0.1:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "email": "alice@example.com",
    "password": "Password123!"
  }'

# User 2
curl -X POST http://127.0.0.1:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "bob",
    "email": "bob@example.com",
    "password": "Password123!"
  }'
```

**Step 2: Login as Alice**
```bash
curl -X POST http://127.0.0.1:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "password": "Password123!"
  }' \
  -c alice_cookies.txt
```

**Step 3: Send internal message to Bob**
```bash
curl -X POST http://127.0.0.1:5000/api/messages/send-internal \
  -H "Content-Type: application/json" \
  -b alice_cookies.txt \
  -d '{
    "recipient_email": "bob@example.com",
    "subject": "Hello Bob!",
    "content": "This is a test internal message from Alice."
  }'
```

**Step 4: Login as Bob and check received messages**
```bash
# Login as Bob
curl -X POST http://127.0.0.1:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "bob",
    "password": "Password123!"
  }' \
  -c bob_cookies.txt

# Check Bob's received messages
curl -X GET "http://127.0.0.1:5000/api/messages/?type=received" \
  -b bob_cookies.txt
```

Bob will see the message from Alice in his received messages!

## Dashboard Display

After creating received messages, your dashboard will show:

### Quick Stats
```
┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────────┐
│  Draft Messages     │  │  Sent Messages      │  │  Received Messages  │
│        2            │  │        5            │  │        3            │
└─────────────────────┘  └─────────────────────┘  └─────────────────────┘
```

### Recent Activity
```
┌────────────────────────────────────────────────────────────┐
│ [RECEIVED]                              Jan 15, 2024       │
│                                                            │
│ Welcome to Voice Messaging!                                │
│ From: demo-sender@example.com                              │
│                                                            │
│ Hello! This is a demo received message...                  │
└────────────────────────────────────────────────────────────┘
```

### Inbox - Received Filter
When you filter by "Received" in the inbox, you'll see all messages sent to you.

## Message Flow Diagram

### Internal Messaging Flow
```
┌─────────┐                                    ┌─────────┐
│ Alice   │                                    │  Bob    │
│ (Sender)│                                    │(Receiver)│
└────┬────┘                                    └────┬────┘
     │                                              │
     │ 1. Send Internal Message                    │
     │    POST /api/messages/send-internal         │
     │    recipient: bob@example.com               │
     │                                              │
     ▼                                              │
┌─────────────────────────────────────────────┐   │
│         Database                             │   │
│                                              │   │
│  ┌──────────────────┐  ┌──────────────────┐│   │
│  │ SENT Message     │  │ RECEIVED Message ││   │
│  │ user_id: Alice   │  │ user_id: Bob     ││   │
│  │ recipient: Bob   │  │ from: Alice      ││   │
│  │ type: SENT       │  │ type: RECEIVED   ││   │
│  └──────────────────┘  └──────────────────┘│   │
└─────────────────────────────────────────────┘   │
     │                                              │
     │ 2. Alice sees in SENT                        │
     │                                              ▼
     │                              3. Bob sees in RECEIVED
     │                                              │
```

## Updating the Compose Form

To allow users to choose between external email and internal messaging, you can update the compose form:

```javascript
// Add a checkbox for internal messaging
<div class="form-group">
    <label>
        <input type="checkbox" id="sendInternal" name="sendInternal">
        Send as internal message (if recipient is registered)
    </label>
</div>

// In the submit handler, check the checkbox
const sendInternal = document.getElementById('sendInternal').checked;

// Use appropriate endpoint
const endpoint = sendInternal ? 
    '/api/messages/send-internal' : 
    '/api/messages/send-email';
```

## Future Enhancements

### Email Receiving via IMAP (Advanced)
To receive actual emails from external sources:

1. **Set up IMAP connection**
   ```python
   import imaplib
   import email
   
   # Connect to Gmail IMAP
   mail = imaplib.IMAP4_SSL('imap.gmail.com')
   mail.login('your-email@gmail.com', 'app-password')
   ```

2. **Create background job to check for new emails**
   ```python
   # Check inbox every 5 minutes
   # Parse emails and create RECEIVED messages
   ```

3. **Parse email content**
   ```python
   # Extract sender, subject, body
   # Create Message with type=RECEIVED
   ```

### Email Receiving via Webhooks (Recommended)
Use services like SendGrid Inbound Parse or Mailgun Routes:

1. Configure webhook URL: `https://your-domain.com/api/messages/receive-email`
2. Service forwards incoming emails to your webhook
3. Parse webhook payload and create RECEIVED messages

## Quick Start

**To see received messages right now:**

```bash
# 1. Make sure app is running
python app.py

# 2. Create demo received messages
python create_demo_messages.py

# 3. Visit dashboard
# Open browser: http://127.0.0.1:5000/dashboard

# 4. Check inbox
# Click "View Messages" and filter by "Received"
```

## Summary

✅ **SENT Messages** - Working (emails you send)  
✅ **RECEIVED Messages** - Working (internal messages + demo)  
✅ **Dashboard Display** - Working (shows all counts)  
✅ **Inbox Filtering** - Working (filter by type)  
⏳ **External Email Receiving** - Not implemented (future feature)

---

**Your received messages feature is now functional! Run the demo script to see it in action.** 📨
