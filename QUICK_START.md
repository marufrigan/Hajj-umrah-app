# 🚀 Quick Start - Test Your App Now!

## ✅ Your Server is Running!

The backend server is **already running** on port 8000!

---

## 🎯 3 Ways to Test the Chatbot

### Method 1: Interactive Web Page (Easiest!) ⭐

1. **Open the test page:**
   - File: `test_chatbot.html` (in your project folder)
   - Double-click it, or open it in your browser
   - Or go to: `file:///Users/maruffarhan/Desktop/untitled%20folder/test_chatbot.html`

2. **Start chatting!**
   - Type a message in any language
   - Click "Send" or press Enter
   - See the chatbot respond!

**Try these:**
- "Where can I find water?"
- "পানি কোথায় পাবো?" (Bangla)
- "أين يمكنني العثور على الماء؟" (Arabic)
- "I need emergency help"

---

### Method 2: API Documentation (Most Complete)

1. **Open in browser:**
   ```
   http://localhost:8000/docs
   ```

2. **Find the chatbot endpoint:**
   - Scroll to **`POST /chatbot/message`**
   - Click on it to expand

3. **Click "Try it out"**

4. **Enter your message:**
   ```json
   {
     "message": "Where can I find water?",
     "language": null
   }
   ```

5. **Click "Execute"** and see the response!

---

### Method 3: Command Line (For Developers)

```bash
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Where can I find water?",
    "language": null
  }'
```

---

## 🌍 Test Multilingual Support

The chatbot supports **4 languages**:

### English
```json
{"message": "Where can I find water?", "language": null}
```

### বাংলা (Bangla)
```json
{"message": "পানি কোথায় পাবো?", "language": null}
```

### العربية (Arabic)
```json
{"message": "أين يمكنني العثور على الماء؟", "language": null}
```

### اردو (Urdu)
```json
{"message": "میں پانی کہاں سے حاصل کر سکتا ہوں؟", "language": null}
```

---

## 🧪 Test Other Features

### Health Check
- Browser: http://localhost:8000/health
- Should return: `{"status": "healthy"}`

### Root Endpoint
- Browser: http://localhost:8000/
- Shows API information

### All Endpoints
- Browser: http://localhost:8000/docs
- Interactive API documentation

---

## 📱 Test Mobile App (Flutter)

### Run on iOS Simulator (Mac):
```bash
cd app_flutter
flutter pub get
flutter run -d ios
```

### Run on Android Emulator:
```bash
cd app_flutter
flutter pub get
flutter run -d android
```

### Run on Physical Device:
1. Connect phone via USB
2. Enable USB debugging (Android) or trust computer (iOS)
3. Run: `flutter run`

---

## 🎯 Quick Test Checklist

- [x] ✅ Server is running (port 8000)
- [ ] Test chatbot via test_chatbot.html
- [ ] Test chatbot via /docs page
- [ ] Test English messages
- [ ] Test Bangla messages
- [ ] Test Arabic messages
- [ ] Test Urdu messages
- [ ] Test emergency intent
- [ ] Test ritual guidance intent
- [ ] Test water location intent

---

## 🐛 Troubleshooting

### Can't access the server?
```bash
# Check if server is running
curl http://localhost:8000/health

# If not running, start it:
cd backend_fastapi
python3 run.py
```

### Port 8000 already in use?
```bash
# Find what's using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

### Chatbot not responding?
- Check server logs in the terminal
- Make sure server started without errors
- Try the health check first: http://localhost:8000/health

---

## 🎉 Success!

If you can:
- ✅ Access http://localhost:8000/docs
- ✅ See chatbot responses
- ✅ Test in multiple languages

**Your app is working perfectly!** 🎊

---

## 📚 More Information

- **Full Testing Guide:** See `HOW_TO_TEST.md`
- **API Documentation:** http://localhost:8000/docs
- **Project Summary:** See `PROJECT_SUMMARY.md`

