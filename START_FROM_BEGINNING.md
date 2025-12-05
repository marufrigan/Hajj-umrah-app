# 🚀 Start From the Beginning - Complete Testing Guide

Follow these steps to test your entire Hajj/Umrah Assistant App from scratch.

---

## 📋 Step 1: Check Prerequisites

### 1.1 Verify Python is Installed
```bash
python3 --version
```
**Expected:** Python 3.9 or higher

### 1.2 Navigate to Project
```bash
cd "/Users/maruffarhan/Desktop/untitled folder"
pwd
```
**Expected:** `/Users/maruffarhan/Desktop/untitled folder`

---

## 📋 Step 2: Start the Backend Server

### 2.1 Navigate to Backend Folder
```bash
cd backend_fastapi
```

### 2.2 Check if Port 8000 is Free
```bash
lsof -ti :8000
```
**If output shows numbers:** Port is busy, kill processes:
```bash
lsof -ti :8000 | xargs kill -9
```

### 2.3 Start the Server
```bash
python3 run.py
```

**Expected Output:**
```
INFO:     Will watch for changes in these directories: ['/Users/maruffarhan/Desktop/untitled folder/backend_fastapi']
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
Background schedulers started
INFO:     Application startup complete.
```

**✅ If you see this:** Server is running!

**❌ If you see "Address already in use":**
- Run: `lsof -ti :8000 | xargs kill -9`
- Then try again

---

## 📋 Step 3: Verify Server is Running

### 3.1 Open a NEW Terminal Window
(Keep the server running in the first terminal)

### 3.2 Test Health Endpoint
```bash
curl http://localhost:8000/health
```

**Expected Response:**
```json
{"status":"healthy"}
```

**✅ If you see this:** Server is healthy!

### 3.3 Test Root Endpoint
```bash
curl http://localhost:8000/
```

**Expected Response:**
```json
{
  "message": "Hajj/Umrah Assistant API",
  "version": "1.0.0",
  "status": "running"
}
```

**✅ If you see this:** API is working!

---

## 📋 Step 4: Test API Documentation

### 4.1 Open in Browser
Go to: **http://localhost:8000/docs**

**Expected:** You should see an interactive API documentation page (Swagger UI)

### 4.2 Test Health Check via Docs
1. Find **`GET /health`**
2. Click **"Try it out"**
3. Click **"Execute"**
4. Check **Response body**

**Expected:**
```json
{
  "status": "healthy"
}
```

**✅ If you see this:** API docs are working!

---

## 📋 Step 5: Test Authentication

### 5.1 Register a New Agency
In the API docs (`/docs`), find **`POST /auth/registerAgency`**:

1. Click **"Try it out"**
2. Replace the request body with:
```json
{
  "name": "Test Agency",
  "contact_person": "John Doe",
  "phone": "+1234567890",
  "email": "test@agency.com",
  "password": "testpassword123"
}
```
3. Click **"Execute"**

**Expected Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**✅ If you see this:** Registration works!

**💾 Save the `access_token`** - you'll need it for protected endpoints!

### 5.2 Test Login
Find **`POST /auth/login`**:

1. Click **"Try it out"**
2. Enter:
   - **username:** `test@agency.com`
   - **password:** `testpassword123`
3. Click **"Execute"**

**Expected Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**✅ If you see this:** Login works!

---

## 📋 Step 6: Test Chatbot

### 6.1 Test via API Docs
Find **`POST /chatbot/message`**:

1. Click **"Try it out"**
2. Enter request body:
```json
{
  "message": "Where can I find water?",
  "language": null
}
```
3. Click **"Execute"**

**Expected Response:**
```json
{
  "response": "For water, please find the nearest water station...",
  "detected_language": "en",
  "intent": "find_water"
}
```

**✅ If you see this:** Chatbot is working!

### 6.2 Test Location Query
```json
{
  "message": "where is king fahad gate 27",
  "language": null
}
```

**Expected:** Detailed location information

**✅ If you see detailed response:** Location queries work!

### 6.3 Test Crowd Status
```json
{
  "message": "is tawaf area crowded?",
  "language": null
}
```

**Expected:** Real-time crowd density information

**✅ If you see density percentage:** Real-time data is working!

### 6.4 Test Multilingual
**English:**
```json
{"message": "Where can I find water?", "language": null}
```

**Bangla:**
```json
{"message": "পানি কোথায় পাবো?", "language": null}
```

**Arabic:**
```json
{"message": "أين يمكنني العثور على الماء؟", "language": null}
```

**✅ If responses are in correct language:** Multilingual support works!

### 6.5 Test via Web Interface
1. Open `test_chatbot.html` in your browser
2. Type a message
3. Click "Send"

**✅ If chatbot responds:** Web interface works!

---

## 📋 Step 7: Test Real-Time Alerts

### 7.1 Test Crowd Alerts
```bash
curl http://localhost:8000/alerts/crowd
```

**Expected:** Array of crowd alerts with density scores

**Example:**
```json
[
  {
    "id": "...",
    "zone_name": "Tawaf",
    "density_score": 0.56,
    "gps_lat": 21.4225,
    "gps_lng": 39.8262,
    "timestamp": "2025-12-05T...",
    "message": "⚠️ Caution: ..."
  }
]
```

**✅ If you see alerts:** Real-time crowd data is working!

### 7.2 Test Heat Alerts
```bash
curl http://localhost:8000/alerts/heat
```

**Expected:** Array of heat alerts (if configured with OpenWeatherMap API)

**✅ If you see alerts or empty array:** Heat alert system is working!

---

## 📋 Step 8: Test Pilgrim Management

### 8.1 Register a Pilgrim
Find **`POST /pilgrim/register`**:

```json
{
  "name": "Ahmed Ali",
  "phone": "+9876543210",
  "language": "bn",
  "tent_id": null,
  "hotel_id": null
}
```

**Expected:** Pilgrim object with ID

**✅ If you see pilgrim data:** Registration works!

### 8.2 Get Pilgrim by Phone
Find **`GET /pilgrim/phone/{phone}`**:

Enter: `+9876543210`

**Expected:** Pilgrim information

**✅ If you see pilgrim data:** Retrieval works!

---

## 📋 Step 9: Test Agency Features (Requires Auth)

### 9.1 Authorize in API Docs
1. Click the **"Authorize"** button (top right)
2. Enter your `access_token` from Step 5.1
3. Click **"Authorize"**

### 9.2 Upload Tent Location
Find **`POST /agency/uploadTent`**:

```json
{
  "block": "A",
  "tent_number": "101",
  "gps_lat": 21.4225,
  "gps_lng": 39.8261
}
```

**Expected:** Success message with tent ID

**✅ If you see success:** Tent upload works!

### 9.3 Get Agency Tents
Find **`GET /agency/tents`**:

**Expected:** List of tents for your agency

**✅ If you see tents:** Retrieval works!

---

## 📋 Step 10: Test Location Services

### 10.1 Get Tent Location
Find **`GET /location/tent/{pilgrim_id}`**:

(Use a pilgrim ID from Step 8)

**Expected:** Tent location with GPS coordinates

**✅ If you see GPS coordinates:** Location service works!

---

## 📋 Step 11: Run Automated Tests

### 11.1 Navigate to Backend
```bash
cd backend_fastapi
```

### 11.2 Run All Tests
```bash
python3 -m pytest tests/ -v
```

**Expected:** All tests pass

**Example Output:**
```
============================= test session starts ==============================
tests/test_auth.py::test_register_agency PASSED
tests/test_auth.py::test_login_success PASSED
tests/test_chatbot.py::test_chatbot_message_english PASSED
...
============================== 31 passed in 6.12s ==============================
```

**✅ If all tests pass:** Everything is working correctly!

---

## 📋 Step 12: Test Mobile App (Flutter)

### 12.1 Navigate to Flutter App
```bash
cd app_flutter
```

### 12.2 Install Dependencies
```bash
flutter pub get
```

### 12.3 Run on iOS Simulator (Mac)
```bash
flutter run -d ios
```

### 12.4 Run on Android Emulator
```bash
flutter run -d android
```

### 12.5 Run on Physical Device
1. Connect device via USB
2. Enable USB debugging (Android) or trust computer (iOS)
3. Run: `flutter run`

**✅ If app launches:** Mobile app is working!

---

## ✅ Complete Checklist

Use this checklist to verify everything:

- [ ] Server starts without errors
- [ ] Health endpoint returns "healthy"
- [ ] API docs accessible at /docs
- [ ] Can register new agency
- [ ] Can login with credentials
- [ ] Chatbot responds to messages
- [ ] Chatbot detects language correctly
- [ ] Chatbot provides location information
- [ ] Chatbot shows real-time crowd data
- [ ] Crowd alerts endpoint returns data
- [ ] Heat alerts endpoint works
- [ ] Can register pilgrim
- [ ] Can retrieve pilgrim by phone
- [ ] Can upload tent location (with auth)
- [ ] Can get tent locations
- [ ] All automated tests pass
- [ ] Flutter app runs (if testing mobile)

---

## 🎯 Quick Test Commands

### Test Everything at Once:
```bash
# Health
curl http://localhost:8000/health

# Chatbot
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "where is king fahad gate 27", "language": null}'

# Crowd Alerts
curl http://localhost:8000/alerts/crowd

# Heat Alerts
curl http://localhost:8000/alerts/heat
```

---

## 🐛 Troubleshooting

### Server Won't Start
- **Problem:** Port 8000 already in use
- **Solution:** `lsof -ti :8000 | xargs kill -9`

### Chatbot Not Responding
- **Problem:** Server not running
- **Solution:** Check server is running, restart if needed

### Tests Failing
- **Problem:** Dependencies not installed
- **Solution:** `pip3 install -r requirements.txt`

### No Real-Time Data
- **Problem:** Scheduler not running
- **Solution:** Check server logs for "Background schedulers started"

---

## 🎉 Success!

If you've completed all steps and checked all boxes:
- ✅ Your backend API is fully functional
- ✅ Chatbot is working with real-time data
- ✅ All features are tested and working
- ✅ Ready for production use!

**Congratulations! Your Hajj/Umrah Assistant App is ready!** 🚀

---

## 📚 Next Steps

1. **Configure Production Settings:**
   - Set up PostgreSQL database
   - Configure Firebase credentials
   - Add OpenWeatherMap API key
   - Set secure SECRET_KEY

2. **Deploy Backend:**
   - Deploy to cloud (AWS, Heroku, etc.)
   - Set up environment variables
   - Configure CORS for production

3. **Deploy Mobile App:**
   - Build release APK/IPA
   - Submit to app stores
   - Configure production API URL

4. **Monitor:**
   - Set up logging
   - Monitor server health
   - Track usage metrics

---

**Need help?** Check the other documentation files:
- `QUICK_REFERENCE.md` - Quick commands
- `HOW_TO_TEST.md` - Detailed testing
- `REALTIME_DATA_STATUS.md` - Real-time data info

