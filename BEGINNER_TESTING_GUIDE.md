# Complete Beginner's Testing Guide

This guide will walk you through testing the Hajj/Umrah Assistant app step-by-step, assuming you have no prior testing experience.

## Table of Contents
1. [What is Testing?](#what-is-testing)
2. [Prerequisites](#prerequisites)
3. [Testing the Backend API](#testing-the-backend-api)
4. [Testing the Flutter App](#testing-the-flutter-app)
5. [Testing the Admin Portal](#testing-the-admin-portal)
6. [Manual Testing with Browser](#manual-testing-with-browser)
7. [Troubleshooting](#troubleshooting)

---

## What is Testing?

Testing means checking if your application works correctly. There are two main types:

1. **Automated Tests** - Code that automatically checks if features work
2. **Manual Tests** - You manually click buttons and check if things work

We'll do both!

---

## Prerequisites

Before testing, make sure you have:

1. ✅ Python installed (check: `python --version`)
2. ✅ PostgreSQL database running
3. ✅ Backend server running
4. ✅ Flutter installed (for app testing)

---

## Part 1: Testing the Backend API

### Step 1: Install Testing Tools

Open your terminal/command prompt and run:

```bash
# Navigate to backend folder
cd backend_fastapi

# Install test dependencies
pip install pytest pytest-asyncio pytest-cov httpx
```

**What this does:** Installs tools needed to run automated tests.

### Step 2: Run Your First Test

```bash
# Make sure you're in backend_fastapi folder
cd backend_fastapi

# Run all tests
pytest
```

**What to expect:**
- You'll see test results in the terminal
- ✅ means test passed
- ❌ means test failed
- You'll see how many tests passed/failed

**Example output:**
```
========================= test session starts =========================
tests/test_auth.py::test_health_check PASSED
tests/test_auth.py::test_register_agency PASSED
...
========================= 25 passed in 2.34s =========================
```

### Step 3: Run Tests with More Details

```bash
# Run with verbose output (shows each test name)
pytest -v

# Run a specific test file
pytest tests/test_auth.py -v

# Run a specific test
pytest tests/test_auth.py::test_health_check -v
```

### Step 4: Run Tests with Coverage Report

```bash
# Run tests and see code coverage
pytest --cov=app --cov-report=html

# This creates a folder called "htmlcov"
# Open htmlcov/index.html in your browser to see coverage report
```

**What is coverage?** It shows which parts of your code were tested.

---

## Part 2: Testing with Browser (Easiest Method)

### Step 1: Start the Backend Server

```bash
cd backend_fastapi
python run.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Open API Documentation

Open your web browser and go to:
```
http://localhost:8000/docs
```

**What you'll see:** A beautiful interactive API documentation page (Swagger UI)

### Step 3: Test Health Check Endpoint

1. On the `/docs` page, find the **GET /health** endpoint
2. Click on it to expand
3. Click the **"Try it out"** button
4. Click **"Execute"** button
5. Look at the response - you should see:
   ```json
   {
     "status": "healthy"
   }
   ```

✅ **Success!** Your backend is working!

### Step 4: Test Agency Registration

1. Find **POST /auth/registerAgency** endpoint
2. Click "Try it out"
3. In the request body, enter:
   ```json
   {
     "name": "My Test Agency",
     "contact_person": "John Doe",
     "phone": "+1234567890",
     "email": "test@example.com",
     "password": "test123456"
   }
   ```
4. Click "Execute"
5. Check the response - you should get an `access_token`

✅ **Success!** Agency registration works!

### Step 5: Test Login

1. Find **POST /auth/login** endpoint
2. Click "Try it out"
3. Enter:
   - username: `test@example.com` (the email you just registered)
   - password: `test123456`
4. Click "Execute"
5. You should get an `access_token`

✅ **Success!** Login works!

### Step 6: Test Chatbot

1. Find **POST /chatbot/message** endpoint
2. Click "Try it out"
3. Enter:
   ```json
   {
     "message": "Where is my tent?",
     "language": "en"
   }
   ```
4. Click "Execute"
5. You should get a response with:
   - `response`: The bot's reply
   - `detected_language`: "en"
   - `intent`: "find_tent"

✅ **Success!** Chatbot works!

### Step 7: Test Different Languages

Try these messages in the chatbot:

**English:**
```json
{
  "message": "I need water",
  "language": "en"
}
```

**Bangla:**
```json
{
  "message": "আমার তাবু কোথায়?",
  "language": "bn"
}
```

**Arabic:**
```json
{
  "message": "أين خيمتي؟",
  "language": "ar"
}
```

---

## Part 3: Testing with cURL (Command Line)

If you prefer command line, use cURL:

### Test Health Check
```bash
curl http://localhost:8000/health
```

**Expected output:**
```json
{"status":"healthy"}
```

### Test Registration
```bash
curl -X POST http://localhost:8000/auth/registerAgency \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Agency",
    "contact_person": "Test Person",
    "phone": "+1111111111",
    "email": "test2@example.com",
    "password": "password123"
  }'
```

### Test Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -d "username=test2@example.com&password=password123"
```

### Test Chatbot
```bash
curl -X POST http://localhost:8000/chatbot/message \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Where is my hotel?",
    "language": "en"
  }'
```

---

## Part 4: Testing the Flutter App

### Step 1: Check Flutter Setup

```bash
# Check Flutter is installed
flutter doctor

# Navigate to app folder
cd app_flutter

# Get dependencies
flutter pub get
```

### Step 2: Run Flutter Tests

```bash
# Run all tests
flutter test

# Run with verbose output
flutter test -v

# Run specific test file
flutter test test/providers/language_provider_test.dart
```

**What to expect:**
- Tests will run and show results
- ✅ means passed
- ❌ means failed

### Step 3: Run the App on Emulator/Device

```bash
# List available devices
flutter devices

# Run on a device
flutter run

# Or specify device
flutter run -d <device-id>
```

### Step 4: Manual App Testing

Once the app is running, test these features:

1. **Language Selection**
   - [ ] App shows language selection screen
   - [ ] Can select Bangla
   - [ ] Can select Arabic
   - [ ] Can select English
   - [ ] Can select Urdu
   - [ ] App saves selection

2. **Home Screen**
   - [ ] All buttons are visible
   - [ ] "Find My Tent" button works
   - [ ] "Find My Hotel" button works
   - [ ] "Chatbot" button works
   - [ ] "Emergency" button works

3. **Chatbot**
   - [ ] Can type a message
   - [ ] Can send message
   - [ ] Bot responds
   - [ ] Response is in correct language

4. **Navigation**
   - [ ] Map loads
   - [ ] Shows current location
   - [ ] Shows destination (if pilgrim registered)

---

## Part 5: Testing the Admin Portal

### Step 1: Open Admin Portal

1. Open `admin_portal/index.html` in your web browser
   - You can drag and drop the file into browser
   - Or use a local server:
     ```bash
     cd admin_portal
     python -m http.server 8080
     # Then open http://localhost:8080
     ```

### Step 2: Test Registration

1. Click "Register" link
2. Fill in the form:
   - Agency Name: "Test Agency"
   - Contact Person: "Test Person"
   - Phone: "+1234567890"
   - Email: "admin@test.com"
   - Password: "test123"
3. Click "Register"
4. Should redirect to dashboard

✅ **Success!** Registration works!

### Step 3: Test Login

1. If logged out, enter:
   - Email: "admin@test.com"
   - Password: "test123"
2. Click "Login"
3. Should see dashboard

✅ **Success!** Login works!

### Step 4: Test Upload Tent

1. Click "Tents" tab
2. Fill in form:
   - Block: "A"
   - Tent Number: "101"
   - GPS Latitude: "21.4225"
   - GPS Longitude: "39.8261"
3. Click "Upload Tent"
4. Should see success message
5. Tent should appear in list below

✅ **Success!** Tent upload works!

### Step 5: Test Upload Hotel

1. Click "Hotels" tab
2. Fill in form:
   - Hotel Name: "Grand Hotel"
   - GPS Latitude: "21.4225"
   - GPS Longitude: "39.8262"
   - Floor: "5"
   - Room: "501"
3. Click "Upload Hotel"
4. Should see success message
5. Hotel should appear in list

✅ **Success!** Hotel upload works!

---

## Part 6: Complete Integration Test

Test the complete flow from start to finish:

### Step 1: Setup Test Data

```bash
# Connect to database
psql -U postgres -d hajj_umrah_db

# Run test data script
\i scripts/test_data.sql

# Exit
\q
```

### Step 2: Test Complete Flow

1. **Agency Side (Admin Portal):**
   - [ ] Register new agency
   - [ ] Login
   - [ ] Upload tent location
   - [ ] Upload hotel location

2. **Backend API:**
   - [ ] Check tent was saved: `GET /agency/tents` (with auth token)
   - [ ] Check hotel was saved: `GET /agency/hotels` (with auth token)

3. **Pilgrim Side (Mobile App):**
   - [ ] Register pilgrim (via API or app)
   - [ ] Get tent location
   - [ ] Get hotel location
   - [ ] Use navigation
   - [ ] Chat with bot
   - [ ] Check alerts

---

## Part 7: Understanding Test Results

### Good Test Results Look Like:

```
========================= test session starts =========================
platform darwin -- Python 3.9.0
collected 25 items

tests/test_auth.py::test_health_check PASSED          [  4%]
tests/test_auth.py::test_register_agency PASSED      [  8%]
tests/test_auth.py::test_login_success PASSED         [ 12%]
...
tests/test_chatbot.py::test_chatbot_message_english PASSED [ 96%]
tests/test_alerts.py::test_get_heat_alerts PASSED    [100%]

========================= 25 passed in 2.34s =========================
```

**This means:** All 25 tests passed! ✅

### Bad Test Results Look Like:

```
tests/test_auth.py::test_login_success FAILED         [ 12%]
...
FAILED tests/test_auth.py::test_login_success - AssertionError: assert 401 == 200
```

**This means:** A test failed. The login test expected status 200 but got 401.

**What to do:**
1. Read the error message
2. Check what went wrong
3. Fix the issue
4. Run tests again

---

## Part 8: Common Testing Scenarios

### Scenario 1: Test All Endpoints

Use the `/docs` page to test each endpoint:

- [ ] GET /health
- [ ] POST /auth/registerAgency
- [ ] POST /auth/login
- [ ] POST /agency/uploadTent (needs auth)
- [ ] POST /agency/uploadHotel (needs auth)
- [ ] GET /agency/tents (needs auth)
- [ ] GET /agency/hotels (needs auth)
- [ ] POST /pilgrim/register
- [ ] GET /pilgrim/{id}
- [ ] GET /location/tent/{pilgrim_id}
- [ ] GET /location/hotel/{pilgrim_id}
- [ ] POST /chatbot/message
- [ ] GET /alerts/heat
- [ ] GET /alerts/crowd

### Scenario 2: Test Error Cases

Test what happens when things go wrong:

1. **Try to register with duplicate email:**
   ```json
   {
     "email": "test@example.com"  // Already exists
   }
   ```
   Should return error 400

2. **Try to login with wrong password:**
   ```
   username: test@example.com
   password: wrongpassword
   ```
   Should return error 401

3. **Try to access protected endpoint without token:**
   - Call `/agency/uploadTent` without Authorization header
   - Should return error 401

4. **Try to get location for non-existent pilgrim:**
   - Use a fake UUID
   - Should return error 404

---

## Troubleshooting

### Problem: "pytest: command not found"

**Solution:**
```bash
pip install pytest
# Or
python -m pip install pytest
```

### Problem: "Module not found" errors

**Solution:**
```bash
# Make sure you're in the right directory
cd backend_fastapi

# Install all requirements
pip install -r requirements.txt
```

### Problem: Tests fail with database errors

**Solution:**
- Tests use in-memory SQLite, so this shouldn't happen
- If it does, check that `conftest.py` is correct
- Make sure you're running from `backend_fastapi` directory

### Problem: Backend server not starting

**Solution:**
```bash
# Check if port 8000 is already in use
# On macOS/Linux:
lsof -i :8000

# Kill the process if needed, then restart
python run.py
```

### Problem: Can't access /docs page

**Solution:**
1. Make sure backend is running: `python run.py`
2. Check the URL: `http://localhost:8000/docs`
3. Try `http://127.0.0.1:8000/docs`
4. Check firewall settings

### Problem: Flutter tests fail

**Solution:**
```bash
# Clean and rebuild
flutter clean
flutter pub get
flutter test
```

---

## Testing Checklist Summary

### Backend API ✅
- [ ] Health check works
- [ ] Can register agency
- [ ] Can login
- [ ] Can upload tent
- [ ] Can upload hotel
- [ ] Can register pilgrim
- [ ] Can get locations
- [ ] Chatbot responds correctly
- [ ] Alerts endpoints work

### Flutter App ✅
- [ ] App launches
- [ ] Language selection works
- [ ] All screens load
- [ ] Navigation works
- [ ] Chatbot works
- [ ] Emergency screen works

### Admin Portal ✅
- [ ] Can register
- [ ] Can login
- [ ] Can upload tent
- [ ] Can upload hotel
- [ ] Can view pilgrims

---

## Next Steps

1. ✅ Run all automated tests
2. ✅ Test manually in browser
3. ✅ Test Flutter app on device
4. ✅ Test admin portal
5. ✅ Test complete integration flow
6. ✅ Document any bugs found
7. ✅ Fix any issues
8. ✅ Re-test after fixes

---

## Tips for Beginners

1. **Start Small:** Test one thing at a time
2. **Use /docs Page:** Easiest way to test API
3. **Read Error Messages:** They tell you what's wrong
4. **Test Happy Path First:** Test normal usage before edge cases
5. **Take Notes:** Write down what works and what doesn't
6. **Ask Questions:** If something doesn't make sense, ask!

---

## Need Help?

If you get stuck:
1. Check the error message carefully
2. Read the troubleshooting section
3. Check that all prerequisites are installed
4. Make sure services are running (database, backend)
5. Try restarting everything

Good luck with testing! 🚀

