# Step-by-Step Testing Instructions

Follow these steps exactly to test your application.

## 🎯 Quick Start (5 Minutes)

### Step 1: Start Backend
```bash
cd backend_fastapi
python run.py
```
**Wait for:** `INFO:     Uvicorn running on http://0.0.0.0:8000`

### Step 2: Open Browser
Go to: **http://localhost:8000/docs**

### Step 3: Test Health Check
1. Find **GET /health**
2. Click "Try it out"
3. Click "Execute"
4. ✅ Should see: `{"status": "healthy"}`

**Congratulations! Your backend is working!** 🎉

---

## 📋 Complete Testing Walkthrough

### TEST 1: Backend Health Check (30 seconds)

**What we're testing:** Is the backend server running?

**Steps:**
1. Open browser: `http://localhost:8000/docs`
2. Find **GET /health** (first endpoint)
3. Click **"Try it out"** button
4. Click **"Execute"** button
5. Look at **"Response body"**

**Expected Result:**
```json
{
  "status": "healthy"
}
```

**✅ If you see this:** Backend is working!
**❌ If you see an error:** Check that `python run.py` is running

---

### TEST 2: Register a New Agency (2 minutes)

**What we're testing:** Can we create a new agency account?

**Steps:**
1. On `/docs` page, find **POST /auth/registerAgency**
2. Click **"Try it out"**
3. In the request body, replace the example with:
   ```json
   {
     "name": "My First Agency",
     "contact_person": "Ahmed Ali",
     "phone": "+1234567890",
     "email": "myagency@test.com",
     "password": "mypassword123"
   }
   ```
4. Click **"Execute"**
5. Look at the response

**Expected Result:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**✅ If you see this:** Registration works!
**❌ If you see error 400:** Email or phone already exists (try different email)

**Save the `access_token`** - you'll need it for protected endpoints!

---

### TEST 3: Login (1 minute)

**What we're testing:** Can we login with the account we just created?

**Steps:**
1. Find **POST /auth/login**
2. Click **"Try it out"**
3. In the form fields, enter:
   - **username:** `myagency@test.com` (the email you used)
   - **password:** `mypassword123` (the password you used)
4. Click **"Execute"**

**Expected Result:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**✅ If you see this:** Login works!

---

### TEST 4: Upload a Tent (2 minutes)

**What we're testing:** Can an agency upload a tent location?

**Steps:**
1. First, get your access token from TEST 3 (login)
2. Find **POST /agency/uploadTent**
3. Click **"Try it out"**
4. Click the **🔒 Authorize** button at the top of the page
5. Enter your token: `Bearer YOUR_TOKEN_HERE` (replace YOUR_TOKEN_HERE)
6. Click **"Authorize"** then **"Close"**
7. Now in the request body, enter:
   ```json
   {
     "block": "A",
     "tent_number": "101",
     "gps_lat": 21.4225,
     "gps_lng": 39.8261
   }
   ```
8. Click **"Execute"**

**Expected Result:**
```json
{
  "message": "Tent uploaded successfully",
  "tent_id": "some-uuid-here"
}
```

**✅ If you see this:** Tent upload works!

---

### TEST 5: Upload a Hotel (2 minutes)

**What we're testing:** Can an agency upload a hotel location?

**Steps:**
1. Find **POST /agency/uploadHotel**
2. Make sure you're authorized (same token from TEST 4)
3. Click **"Try it out"**
4. Enter:
   ```json
   {
     "name": "Grand Makkah Hotel",
     "gps_lat": 21.4225,
     "gps_lng": 39.8262,
     "floor": 5,
     "room": "501"
   }
   ```
5. Click **"Execute"**

**Expected Result:**
```json
{
  "message": "Hotel uploaded successfully",
  "hotel_id": "some-uuid-here"
}
```

**✅ If you see this:** Hotel upload works!

---

### TEST 6: Register a Pilgrim (2 minutes)

**What we're testing:** Can we register a new pilgrim?

**Steps:**
1. Find **POST /pilgrim/register**
2. Click **"Try it out"**
3. Enter (use the tent_id and hotel_id from previous tests):
   ```json
   {
     "name": "Ahmed Rahman",
     "phone": "+8801712345678",
     "language": "bn",
     "tent_id": "YOUR_TENT_ID_FROM_TEST_4",
     "hotel_id": "YOUR_HOTEL_ID_FROM_TEST_5"
   }
   ```
   **Note:** If you don't have IDs, you can leave tent_id and hotel_id as null:
   ```json
   {
     "name": "Ahmed Rahman",
     "phone": "+8801712345678",
     "language": "bn"
   }
   ```
4. Click **"Execute"**

**Expected Result:**
```json
{
  "id": "pilgrim-uuid",
  "name": "Ahmed Rahman",
  "phone": "+8801712345678",
  "language": "bn",
  ...
}
```

**✅ If you see this:** Pilgrim registration works!
**Save the pilgrim `id`** for next tests!

---

### TEST 7: Get Tent Location (1 minute)

**What we're testing:** Can we get the tent location for a pilgrim?

**Steps:**
1. Find **GET /location/tent/{pilgrim_id}**
2. Click **"Try it out"**
3. Enter the pilgrim_id from TEST 6
4. Click **"Execute"**

**Expected Result:**
```json
{
  "id": "tent-uuid",
  "gps_lat": 21.4225,
  "gps_lng": 39.8261,
  "block": "A",
  "tent_number": "101"
}
```

**✅ If you see this:** Location retrieval works!

---

### TEST 8: Test Chatbot - English (1 minute)

**What we're testing:** Does the chatbot understand and respond?

**Steps:**
1. Find **POST /chatbot/message**
2. Click **"Try it out"**
3. Enter:
   ```json
   {
     "message": "Where is my tent?",
     "language": "en"
   }
   ```
4. Click **"Execute"**

**Expected Result:**
```json
{
  "response": "To find your tent, please click the 'Find My Tent' button...",
  "detected_language": "en",
  "intent": "find_tent"
}
```

**✅ If you see this:** Chatbot works!

---

### TEST 9: Test Chatbot - Bangla (1 minute)

**What we're testing:** Does the chatbot work in Bangla?

**Steps:**
1. Same endpoint: **POST /chatbot/message**
2. Enter:
   ```json
   {
     "message": "আমার তাবু কোথায়?",
     "language": "bn"
   }
   ```
3. Click **"Execute"**

**Expected Result:**
```json
{
  "response": "আপনার তাবু খুঁজতে, দয়া করে 'আমার তাবু' বাটনে ক্লিক করুন...",
  "detected_language": "bn",
  "intent": "find_tent"
}
```

**✅ If you see this:** Multilingual chatbot works!

---

### TEST 10: Test Different Chatbot Intents (3 minutes)

**Test Water Intent:**
```json
{
  "message": "Where can I find water?",
  "language": "en"
}
```
Expected intent: `"find_water"`

**Test Emergency Intent:**
```json
{
  "message": "I need emergency help",
  "language": "en"
}
```
Expected intent: `"emergency"`

**Test Ritual Intent:**
```json
{
  "message": "How do I perform Tawaf?",
  "language": "en"
}
```
Expected intent: `"help_ritual"`

**✅ If all return correct intents:** Intent classification works!

---

### TEST 11: Get Heat Alerts (30 seconds)

**What we're testing:** Can we retrieve heat alerts?

**Steps:**
1. Find **GET /alerts/heat**
2. Click **"Try it out"**
3. Click **"Execute"**

**Expected Result:**
```json
[
  {
    "id": "...",
    "temperature": 45.0,
    "heat_index": 50.0,
    "level": "danger",
    "timestamp": "2024-01-01T12:00:00",
    "message": "⚠️ বিপদ! এখন খুবই গরম..."
  }
]
```

**✅ If you see this:** Heat alerts work!

---

### TEST 12: Get Crowd Alerts (30 seconds)

**What we're testing:** Can we retrieve crowd alerts?

**Steps:**
1. Find **GET /alerts/crowd**
2. Click **"Try it out"**
3. Click **"Execute"**

**Expected Result:**
```json
[
  {
    "id": "...",
    "zone_name": "Jamarat",
    "density_score": 0.75,
    "timestamp": "2024-01-01T12:00:00",
    "message": "⚠️ বিপদ! বর্তমানে এই এলাকায় ভিড় খুব বেশি..."
  }
]
```

**✅ If you see this:** Crowd alerts work!

---

## 🧪 Running Automated Tests

### Step 1: Install Test Tools
```bash
cd backend_fastapi
pip install pytest pytest-asyncio pytest-cov
```

### Step 2: Run All Tests
```bash
pytest
```

**What you'll see:**
```
========================= test session starts =========================
tests/test_auth.py::test_health_check PASSED
tests/test_auth.py::test_register_agency PASSED
...
========================= 25 passed in 2.34s =========================
```

**✅ 25 passed = All tests successful!**

### Step 3: Run Specific Test
```bash
# Test only authentication
pytest tests/test_auth.py -v

# Test only chatbot
pytest tests/test_chatbot.py -v
```

---

## 📱 Testing Flutter App

### Step 1: Get Dependencies
```bash
cd app_flutter
flutter pub get
```

### Step 2: Run Tests
```bash
flutter test
```

### Step 3: Run App
```bash
# List available devices
flutter devices

# Run on device/emulator
flutter run
```

### Step 4: Manual Testing Checklist

Once app is running:

- [ ] **Splash Screen:** App shows logo and loading
- [ ] **Language Selection:** Can choose Bangla, Arabic, English, Urdu
- [ ] **Home Screen:** All buttons visible and clickable
- [ ] **Find Tent:** Opens navigation (if pilgrim registered)
- [ ] **Find Hotel:** Opens navigation (if pilgrim registered)
- [ ] **Chatbot:** Can type and send messages
- [ ] **Emergency:** Shows emergency contacts
- [ ] **Ritual Guide:** Shows Hajj/Umrah steps
- [ ] **Settings:** Can change language

---

## 🌐 Testing Admin Portal

### Step 1: Open Portal
```bash
cd admin_portal
python -m http.server 8080
```
Then open: **http://localhost:8080**

### Step 2: Test Registration
1. Click "Register"
2. Fill form and submit
3. ✅ Should redirect to dashboard

### Step 3: Test Login
1. Enter email and password
2. Click "Login"
3. ✅ Should see dashboard

### Step 4: Test Upload Tent
1. Click "Tents" tab
2. Fill form with GPS coordinates
3. Click "Upload Tent"
4. ✅ Should see tent in list

### Step 5: Test Upload Hotel
1. Click "Hotels" tab
2. Fill form
3. Click "Upload Hotel"
4. ✅ Should see hotel in list

---

## ✅ Testing Summary

After completing all tests, you should have verified:

### Backend API ✅
- [x] Server is running
- [x] Can register agency
- [x] Can login
- [x] Can upload tent
- [x] Can upload hotel
- [x] Can register pilgrim
- [x] Can get locations
- [x] Chatbot works in multiple languages
- [x] Can get alerts

### Flutter App ✅
- [x] App launches
- [x] All screens work
- [x] Navigation works
- [x] Chatbot works

### Admin Portal ✅
- [x] Registration works
- [x] Login works
- [x] Can upload locations

---

## 🐛 What to Do If Tests Fail

1. **Read the error message** - It tells you what's wrong
2. **Check the server is running** - `python run.py` should be active
3. **Check database connection** - Make sure PostgreSQL is running
4. **Check API URL** - Should be `http://localhost:8000`
5. **Try again** - Sometimes it's just a temporary issue

---

## 📝 Notes

- **Save your tokens** - You'll need them for protected endpoints
- **Use /docs page** - Easiest way to test API
- **Test one thing at a time** - Don't rush
- **Read responses carefully** - They tell you if it worked

---

## 🎉 Congratulations!

If all tests pass, your application is working correctly!

Next steps:
1. Test on real devices
2. Test with real data
3. Test edge cases
4. Test error handling
5. Deploy to production

Good luck! 🚀

