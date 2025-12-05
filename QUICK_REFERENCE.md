# 🚀 Quick Reference Guide

## ✅ Server Status

**Server is running on:** http://localhost:8000  
**Health Check:** http://localhost:8000/health  
**API Docs:** http://localhost:8000/docs

---

## 🔧 Common Commands

### Start Server
```bash
cd backend_fastapi
python3 run.py
```

### Stop Server
Press `Ctrl+C` in the terminal where server is running

### If Port 8000 is Busy
```bash
# Kill processes on port 8000
lsof -ti :8000 | xargs kill -9

# Then restart
cd backend_fastapi
python3 run.py
```

### Check Server Status
```bash
curl http://localhost:8000/health
```

---

## 🤖 Test Chatbot

### Via Web Interface
1. Open `test_chatbot.html` in browser
2. Or visit: http://localhost:8000/docs

### Via Command Line
```bash
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "where is king fahad gate 27", "language": null}'
```

---

## 📊 Check Real-Time Data

### Crowd Alerts
```bash
curl http://localhost:8000/alerts/crowd
```

### Heat Alerts
```bash
curl http://localhost:8000/alerts/heat
```

---

## 🧪 Test Questions

**Location:**
- "where is king fahad gate 27"
- "find gate 27"

**Crowd Status:**
- "is tawaf area crowded?"
- "is jamarat busy?"
- "how crowded is safa marwa?"

**Rituals:**
- "how do I perform tawaf?"
- "what is sa'i?"

**Emergency:**
- "I need emergency help"
- "help me"

---

## 🌍 Languages Supported

- English
- বাংলা (Bangla)
- العربية (Arabic)
- اردو (Urdu)

---

## 📁 Important Files

- **Server:** `backend_fastapi/run.py`
- **Chatbot:** `backend_fastapi/app/routers/chatbot.py`
- **Test Page:** `test_chatbot.html`
- **API Docs:** http://localhost:8000/docs

---

## ⚡ Quick Troubleshooting

**Problem:** Port 8000 already in use  
**Solution:** `lsof -ti :8000 | xargs kill -9`

**Problem:** Server not responding  
**Solution:** Check if server is running, restart if needed

**Problem:** Chatbot not giving helpful answers  
**Solution:** Server needs restart to load new code

---

## ✅ Everything Working!

- ✅ Server running
- ✅ Real-time crowd data
- ✅ Real-time heat alerts
- ✅ Multilingual chatbot
- ✅ Location queries
- ✅ Crowd status queries

**Your app is ready to use!** 🎉

