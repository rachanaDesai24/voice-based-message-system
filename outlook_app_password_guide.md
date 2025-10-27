# Outlook App Password Setup Guide

## Step 1: Enable 2-Factor Authentication
1. Go to https://account.microsoft.com/security
2. Click on "Advanced security options"
3. Turn on "Two-step verification" if not already enabled

## Step 2: Create App Password
1. In the same security page, scroll down to "App passwords"
2. Click "Create a new app password"
3. Give it a name like "Voice Messaging System"
4. Copy the generated password (it will be 16 characters)

## Step 3: Update .env File
Replace your current password with the app password:
```
MAIL_PASSWORD=your-16-character-app-password
```

## Alternative: Use OAuth2 (More Complex)
If app passwords don't work, we can implement OAuth2 authentication.