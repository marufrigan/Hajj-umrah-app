# Video Script: How to Test the App

Use this script if you want to create a video tutorial or follow along step-by-step.

## Introduction (30 seconds)

"Hi! Today I'll show you how to test the Hajj/Umrah Assistant app. We'll test the backend API, the mobile app, and the admin portal. Let's get started!"

---

## Part 1: Testing Backend API (5 minutes)

### Scene 1: Starting the Server

**Say:** "First, let's start the backend server."

**Do:**
1. Open terminal
2. `cd backend_fastapi`
3. `python run.py`

**Say:** "Great! The server is running on port 8000. You can see it says 'Uvicorn running'."

---

### Scene 2: Opening API Documentation

**Say:** "Now let's open the API documentation in our browser."

**Do:**
1. Open browser
2. Go to `http://localhost:8000/docs`

**Say:** "This is Swagger UI - an interactive API documentation. It's the easiest way to test our API."

---

### Scene 3: Testing Health Check

**Say:** "Let's start with the simplest test - the health check."

**Do:**
1. Find GET /health endpoint
2. Click "Try it out"
3. Click "Execute"

**Say:** "Perfect! We got a response saying the status is 'healthy'. This means our backend is working correctly."

---

### Scene 4: Registering an Agency

**Say:** "Now let's test registering a new agency."

**Do:**
1. Find POST /auth/registerAgency
2. Click "Try it out"
3. Fill in the form:
   - Name: "Test Agency"
   - Contact: "John Doe"
   - Phone: "+1234567890"
   - Email: "test@example.com"
   - Password: "test123"
4. Click "Execute"

**Say:** "Excellent! We got an access token back. This means registration works. Save this token - we'll need it later."

---

### Scene 5: Testing Login

**Say:** "Let's test logging in with the account we just created."

**Do:**
1. Find POST /auth/login
2. Click "Try it out"
3. Enter email and password
4. Click "Execute"

**Say:** "Perfect! We got another access token. Login is working correctly."

---

### Scene 6: Testing Chatbot

**Say:** "Now let's test the chatbot - one of the key features."

**Do:**
1. Find POST /chatbot/message
2. Click "Try it out"
3. Enter: `{"message": "Where is my tent?", "language": "en"}`
4. Click "Execute"

**Say:** "Great! The chatbot responded correctly. It detected the intent as 'find_tent' and gave us a helpful response."

**Do:** Test with Bangla message
```json
{
  "message": "আমার তাবু কোথায়?",
  "language": "bn"
}
```

**Say:** "And it works in Bangla too! The chatbot is multilingual."

---

## Part 2: Running Automated Tests (2 minutes)

### Scene 7: Running pytest

**Say:** "Now let's run the automated tests. These are code that automatically checks if everything works."

**Do:**
1. Open new terminal
2. `cd backend_fastapi`
3. `pytest -v`

**Say:** "Look at all these tests running. Each one checks a different feature. All passed! That's 25 tests, all successful."

---

## Part 3: Testing Flutter App (3 minutes)

### Scene 8: Running Flutter Tests

**Say:** "Let's test the Flutter mobile app."

**Do:**
1. `cd app_flutter`
2. `flutter test`

**Say:** "The Flutter tests are running. All passed!"

---

### Scene 9: Running the App

**Say:** "Now let's run the actual app on an emulator or device."

**Do:**
1. `flutter devices` (show available devices)
2. `flutter run`

**Say:** "The app is launching. You can see the splash screen, then language selection."

**Do:** Navigate through the app:
- Select language
- Show home screen
- Click chatbot
- Send a message
- Show navigation

**Say:** "Everything is working! The app can navigate, chat with the bot, and all features are functional."

---

## Part 4: Testing Admin Portal (2 minutes)

### Scene 10: Opening Admin Portal

**Say:** "Finally, let's test the admin portal for agencies."

**Do:**
1. `cd admin_portal`
2. `python -m http.server 8080`
3. Open browser to `http://localhost:8080`

**Say:** "Here's the admin portal. Agencies can use this to manage their tents and hotels."

---

### Scene 11: Testing Registration and Upload

**Do:**
1. Click Register
2. Fill form and register
3. Login
4. Upload a tent
5. Upload a hotel

**Say:** "Perfect! The agency can register, login, and upload locations. Everything works!"

---

## Conclusion (30 seconds)

**Say:** "So we've tested:
- ✅ Backend API - all endpoints working
- ✅ Automated tests - all passing
- ✅ Flutter app - all features working
- ✅ Admin portal - fully functional

The application is ready to use! If you want to test it yourself, follow the step-by-step guide in the documentation. Thanks for watching!"

---

## Tips for Recording

1. **Speak clearly** - Explain what you're doing
2. **Show the screen** - Make sure viewers can see what you're clicking
3. **Highlight important parts** - Use cursor to point at key elements
4. **Take your time** - Don't rush through the steps
5. **Show errors too** - If something fails, show how to fix it

---

## Quick Reference Card

**Backend Testing:**
1. Start server: `python run.py`
2. Open: `http://localhost:8000/docs`
3. Test endpoints one by one

**Automated Tests:**
1. `cd backend_fastapi`
2. `pytest -v`

**Flutter Testing:**
1. `cd app_flutter`
2. `flutter test`
3. `flutter run`

**Admin Portal:**
1. `cd admin_portal`
2. `python -m http.server 8080`
3. Open browser

---

Good luck with your testing! 🎥

