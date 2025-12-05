# How to Test from Website - Step by Step

## 🚀 Method 1: Open HTML File Directly

### Step 1: Find the File
Look for this file in your project folder:
```
test_chatbot.html
```

### Step 2: Open It
**Option A - Double Click:**
- Find `test_chatbot.html` in Finder
- Double-click it
- It will open in your default browser

**Option B - Right Click:**
- Right-click on `test_chatbot.html`
- Choose "Open With" → Select your browser (Chrome, Firefox, Safari)

**Option C - Drag & Drop:**
- Open your browser
- Drag `test_chatbot.html` into the browser window

---

## 🎯 Method 2: Open from Terminal

### Step 1: Open Terminal
Press `Cmd + Space`, type "Terminal", press Enter

### Step 2: Navigate to Folder
```bash
cd "/Users/maruffarhan/Desktop/untitled folder"
```

### Step 3: Open in Browser
```bash
# For Chrome:
open -a "Google Chrome" test_chatbot.html

# For Safari:
open -a Safari test_chatbot.html

# For Default Browser:
open test_chatbot.html
```

---

## ✅ What You'll See

When you open the file, you should see:
- A chat interface
- A text box at the bottom
- A "Send" button
- Status showing "Connected" or "Disconnected"

---

## 🧪 How to Test

### 1. Check Connection
- Look at the top - it should say "🟢 Connected" or "🔴 Disconnected"
- If disconnected, make sure your server is running

### 2. Type Your Question
In the text box, type one of these:

**Bangla:**
```
সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে
```

**English:**
```
i want to go for umrah in september from bangladesh how much will it cost
```

### 3. Click Send
- Click the "Send" button OR
- Press Enter on your keyboard

### 4. Wait for Response
- You'll see your message appear
- Then the bot's response will appear below
- It should show detailed Umrah package information

---

## 📋 Test Questions to Try

### Umrah Price:
- `সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে`
- `umrah package price september bangladesh`

### Umrah Guide:
- `উমরাহ কিভাবে করবো`
- `how to perform umrah`

### Ihram:
- `ইহরাম কিভাবে পরবো`
- `how to wear ihram`

### Budget:
- `উমরাহর জন্য কত টাকা সঞ্চয় করতে হবে`
- `how much should i save for umrah`

---

## 🔧 Troubleshooting

### Problem: "Disconnected" or No Response

**Solution 1: Check Server**
```bash
# Check if server is running
lsof -ti :8000
```

If nothing shows, start the server:
```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
python3 run.py
```

**Solution 2: Check Browser Console**
1. Press `F12` or `Cmd + Option + I` (Mac)
2. Click "Console" tab
3. Look for errors (red text)
4. Take a screenshot and check what the error says

**Solution 3: Check Server URL**
- Make sure the HTML file is trying to connect to: `http://localhost:8000`
- If your server is on a different port, you need to update the HTML file

---

### Problem: Page Won't Open

**Solution:**
- Make sure you're opening the `.html` file, not a `.md` file
- Try a different browser
- Check file permissions

---

### Problem: Slow Response

**Solution:**
- Wait 5-10 seconds (first request can be slow)
- Check server logs for errors
- The OpenWeatherMap API error is OK - it won't affect Umrah features

---

## 🎯 Quick Checklist

Before testing:
- [ ] Server is running (`python3 run.py` in backend_fastapi folder)
- [ ] Opened `test_chatbot.html` in browser
- [ ] See "Connected" status (green dot)
- [ ] Text box is visible at bottom

When testing:
- [ ] Type a question
- [ ] Click Send or press Enter
- [ ] Wait for response
- [ ] See detailed answer

---

## 📸 What a Good Response Looks Like

For Umrah Price, you should see something like:

```
📊 সেপ্টেম্বর মাসে উমরাহ প্যাকেজের সম্পূর্ণ তথ্য (Bangladesh থেকে):

✈️ ফ্লাইট তথ্য:
   • রুট: Dhaka To Jeddah
   • ইকোনমি: $600 (রাউন্ড ট্রিপ: $1200)
   • ব্যবসায়িক: $1200
   • সময়: 6h 30m

🏨 হোটেল তথ্য:
   • ক্যাটাগরি: 4 Star Hotel
   • হারাম থেকে দূরত্ব: 500m-1km
   • প্রতি রাত: $80
   • 7 রাতের মোট: $560

🚕 পরিবহন খরচ:
   • স্থানীয় ট্যাক্সি: $XX
   • মক্কা-মদিনা ট্রেন: $50
   • বিমানবন্দর ট্রান্সফার: $60
   • মোট: $XXX

🏢 এজেন্সি তুলনা:
   1. Al-Hijrah Tours: $1760
      (Flight, 3 Star Hotel, Transportation)
   2. Al-Makkah Travel: $2750
      (Flight, 4 Star Hotel, Transportation)
   3. Biman Bangladesh Umrah: $1980
      (Flight, 3-4 Star Hotel, Transportation)

💰 মোট আনুমানিক খরচ: $XXXX

💡 পরামর্শ:
   • Compare at least 3-4 agencies before booking.
   • Check visa requirements for your country.
   • Book flights 2-3 months in advance for better prices.
```

---

## 🎉 That's It!

You're ready to test! Just open `test_chatbot.html` and start asking questions!

