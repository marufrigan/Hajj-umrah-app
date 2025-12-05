# Quick Test Guide - 3 Simple Steps

## ✅ Step 1: Open Chatbot Tester

**Open this file in your browser:**
```
test_chatbot.html
```

Just double-click it or drag it into your browser.

---

## ✅ Step 2: Test These 5 Questions

### 1. Umrah Price (Bangla)
**Type:** `সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে`

**Or in English:** `i want to go for umrah in september from bangladesh how much will it cost`

---

### 2. Umrah Guide
**Type:** `উমরাহ কিভাবে করবো`

**Or:** `how to perform umrah`

---

### 3. Ihram Guide  
**Type:** `ইহরাম কিভাবে পরবো`

**Or:** `how to wear ihram`

---

### 4. Budget Calculator
**Type:** `উমরাহর জন্য কত টাকা সঞ্চয় করতে হবে`

**Or:** `how much should i save for umrah`

---

### 5. Hadith Reference
**Type:** `উমরাহ সম্পর্কে হাদীস`

**Or:** `hadith about umrah`

---

## ✅ Step 3: What You Should See

For **Umrah Price**, you should see:
- ✈️ Flight prices
- 🏨 Hotel costs  
- 🚕 Transportation
- 🏢 Agency comparison
- 💰 Total cost

For **Umrah Guide**, you should see:
- Step-by-step instructions
- 📹 Video links
- 📚 Hadith references

---

## 🔧 If It Doesn't Work

### Option 1: Test with Browser
1. Open `test_chatbot.html` in Chrome/Firefox
2. Type your question
3. Click Send

### Option 2: Test with Terminal
Open terminal and run:

```bash
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে", "language": "bn"}'
```

### Option 3: Check Server
```bash
# Check if server is running
lsof -ti :8000

# If not running, start it:
cd backend_fastapi
python3 run.py
```

---

## 📝 Notes

- The OpenWeatherMap API error is OK - it won't affect Umrah features
- Server might be slow at first - wait a few seconds
- All features work in Bangla, English, Arabic, and Urdu

---

## 🎯 Quick Test Checklist

- [ ] Opened test_chatbot.html
- [ ] Tested Umrah price question
- [ ] Got detailed breakdown
- [ ] Tested Umrah guide
- [ ] Got step-by-step instructions
- [ ] Tested in different languages

**That's it! You're done!** 🎉

