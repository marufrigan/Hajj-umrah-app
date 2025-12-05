# 🚀 How to Test Your App & Chatbot

## Quick Start - Test the Chatbot in 2 Minutes!

### Step 1: Start the Backend Server

The server should already be running in the background. If not, run:

```bash
cd backend_fastapi
python3 run.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Open API Documentation

Open your web browser and go to:
**http://localhost:8000/docs**

This is an interactive API documentation page where you can test all endpoints!

### Step 3: Test the Chatbot! 🤖

1. **Find the Chatbot Endpoint:**
   - Scroll down to find **`POST /chatbot/message`**
   - Click on it to expand

2. **Click "Try it out"** button

3. **Enter a test message:**
   Replace the example JSON with:
   ```json
   {
     "message": "Where can I find water?",
     "language": null
   }
   ```

4. **Click "Execute"**

5. **See the Response!** 🎉
   You should see something like:
   ```json
   {
     "response": "You can find water stations near the prayer areas...",
     "detected_language": "en",
     "intent": "water_location"
   }
   ```

### Step 4: Try Different Languages! 🌍

The chatbot supports **4 languages**: English, Bangla (বাংলা), Arabic (العربية), and Urdu (اردو)

**Test in Bangla:**
```json
{
  "message": "পানি কোথায় পাবো?",
  "language": null
}
```

**Test in Arabic:**
```json
{
  "message": "أين يمكنني العثور على الماء؟",
  "language": null
}
```

**Test in Urdu:**
```json
{
  "message": "میں پانی کہاں سے حاصل کر سکتا ہوں؟",
  "language": null
}
```

---

## 🧪 Test Other Features

### Test Health Check
1. Find **`GET /health`**
2. Click "Try it out" → "Execute"
3. Should see: `{"status": "healthy"}`

### Test Root Endpoint
1. Find **`GET /`**
2. Click "Try it out" → "Execute"
3. Should see API information

### Test Chatbot with Different Intents

**Emergency:**
```json
{
  "message": "I need emergency help",
  "language": null
}
```

**Ritual Guidance:**
```json
{
  "message": "How do I perform Tawaf?",
  "language": null
}
```

**Water Location:**
```json
{
  "message": "Where is the water station?",
  "language": null
}
```

---

## 📱 Test with Flutter App (Mobile)

### Option 1: Run on Emulator/Simulator

```bash
cd app_flutter

# Get dependencies
flutter pub get

# Run on iOS Simulator (Mac only)
flutter run -d ios

# Or run on Android Emulator
flutter run -d android
```

### Option 2: Run on Physical Device

1. Connect your phone via USB
2. Enable USB debugging (Android) or trust computer (iOS)
3. Run: `flutter run`

### Option 3: Build APK (Android)

```bash
cd app_flutter
flutter build apk
```

The APK will be in: `app_flutter/build/app/outputs/flutter-apk/app-release.apk`

---

## 🌐 Test via Command Line (curl)

If you prefer command line, you can test the chatbot using `curl`:

### Test Chatbot:
```bash
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Where can I find water?",
    "language": null
  }'
```

### Test Health:
```bash
curl http://localhost:8000/health
```

### Test Root:
```bash
curl http://localhost:8000/
```

---

## 🎯 Quick Test Checklist

- [ ] Backend server is running (port 8000)
- [ ] Can access http://localhost:8000/docs
- [ ] Health check returns `{"status": "healthy"}`
- [ ] Chatbot responds to English messages
- [ ] Chatbot detects Bangla language
- [ ] Chatbot detects Arabic language
- [ ] Chatbot detects Urdu language
- [ ] Chatbot handles emergency intents
- [ ] Chatbot handles ritual guidance intents
- [ ] Chatbot handles water location intents

---

## 🐛 Troubleshooting

### Server won't start?
```bash
# Check if port 8000 is already in use
lsof -i :8000

# Kill the process if needed
kill -9 <PID>
```

### Can't access /docs?
- Make sure server is running
- Try: http://127.0.0.1:8000/docs
- Check firewall settings

### Chatbot not responding?
- Check server logs in the terminal
- Make sure the server started without errors
- Try the health check endpoint first

### Flutter app can't connect?
- Make sure backend is running on port 8000
- Check `app_flutter/lib/services/api_service.dart` for correct API URL
- For Android emulator, use `10.0.2.2:8000` instead of `localhost:8000`

---

## 📞 Need Help?

1. Check server logs in the terminal where you ran `python3 run.py`
2. Check browser console (F12) for any errors
3. Verify all dependencies are installed: `pip3 list` in backend_fastapi folder

---

## 🎉 Success Indicators

✅ You can see the API docs at http://localhost:8000/docs
✅ Health check returns healthy status
✅ Chatbot responds to messages in multiple languages
✅ Chatbot correctly detects language automatically
✅ Chatbot handles different intents (emergency, water, rituals)

**Congratulations! Your app is working!** 🎊

