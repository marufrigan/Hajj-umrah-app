# What to Do Now - Simple 3 Steps

## ✅ STEP 1: Start the Server

Open **Terminal** (Press `Cmd + Space`, type "Terminal", press Enter)

Then copy and paste these commands **one by one**:

```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
source venv/bin/activate
python3 run.py
```

**Wait for this message:**
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**⚠️ IMPORTANT:** Keep this terminal window open! Don't close it.

---

## ✅ STEP 2: Open the Chatbot Website

1. Go to your project folder
2. Find the file: `test_chatbot.html`
3. **Double-click it** to open in your browser
   - OR right-click → Open With → Chrome/Safari

You should see a chat interface.

---

## ✅ STEP 3: Test the Chatbot

In the chatbot, type one of these:

### Test 1 - Umrah Guide (Bangla):
```
umrah kivabe korbo
```

### Test 2 - Umrah Price (Bangla):
```
সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে
```

### Test 3 - Umrah Guide (English):
```
how to perform umrah
```

### Test 4 - Budget Calculator:
```
উমরাহর জন্য কত টাকা সঞ্চয় করতে হবে
```

**Click "Send" or press Enter**

---

## 🎯 What You Should See

For **Umrah Guide**, you'll get:
- Step-by-step instructions
- Video links
- Hadith references

For **Umrah Price**, you'll get:
- ✈️ Flight prices
- 🏨 Hotel costs
- 🚕 Transportation
- 🏢 Agency comparison
- 💰 Total cost

---

## ❌ If Something Doesn't Work

### Problem: Server won't start
**Solution:**
```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
source venv/bin/activate
pip install -r requirements.txt
python3 run.py
```

### Problem: "Disconnected" in browser
**Solution:** Make sure server is running (Step 1)

### Problem: No response from chatbot
**Solution:** 
- Wait 5-10 seconds
- Check server terminal for errors
- Refresh browser page

---

## 📝 Quick Checklist

- [ ] Terminal open
- [ ] Server running (see "Application startup complete")
- [ ] Browser open with test_chatbot.html
- [ ] Typed a test question
- [ ] Got a response

---

## 🎉 That's It!

Once you see the chatbot responding, you're all set! Try different questions in different languages.

