# Simple Testing Guide - How to Test Umrah Features

## Step 1: Open the Chatbot Tester

1. Open the file `test_chatbot.html` in your web browser
   - Double-click the file, OR
   - Right-click → Open With → Your Browser

2. You should see a chat interface

## Step 2: Test Umrah Package Price (Bangla)

**Type this in Bangla:**
```
সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে
```

**Or in English:**
```
I want to go for umrah in september month from bangladesh how much will it cost
```

**Expected Result:** You should get a detailed breakdown with:
- Flight prices
- Hotel costs
- Transportation
- Agency comparison
- Total cost

## Step 3: Test Umrah Guide

**Type:**
```
উমরাহ কিভাবে করবো
```

**Or:**
```
how to perform umrah
```

**Expected Result:** Step-by-step guide with video links

## Step 4: Test Ihram Guide

**Type:**
```
ইহরাম কিভাবে পরবো
```

**Or:**
```
how to wear ihram
```

**Expected Result:** Detailed Ihram instructions with video

## Step 5: Test Budget Calculator

**Type:**
```
উমরাহর জন্য কত টাকা সঞ্চয় করতে হবে
```

**Or:**
```
how much should i save for umrah
```

**Expected Result:** Budget calculation with savings recommendations

## Step 6: Test in Different Languages

### English:
- "umrah package price september"
- "umrah guide"
- "ihram guide"
- "umrah budget"

### Bangla:
- "উমরাহ প্যাকেজ দাম"
- "উমরাহ নির্দেশিকা"
- "ইহরাম নির্দেশিকা"
- "উমরাহ বাজেট"

### Urdu:
- "عمرہ پیکیج قیمت"
- "عمرہ گائیڈ"
- "احرام گائیڈ"

### Arabic:
- "سعر حزمة العمرة"
- "دليل العمرة"

## Quick Test Commands

If the HTML file doesn't work, you can test using curl:

```bash
# Test Umrah Price (Bangla)
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে", "language": "bn"}'

# Test Umrah Guide (English)
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "how to perform umrah", "language": "en"}'

# Test Budget Calculator
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "how much should i save for umrah", "language": "en"}'
```

## Troubleshooting

### If server is not responding:
1. Check if server is running:
   ```bash
   lsof -ti :8000
   ```
   If nothing shows, start the server:
   ```bash
   cd backend_fastapi
   python3 run.py
   ```

### If you see API key errors:
- The OpenWeatherMap error is OK - it won't affect Umrah features
- The heat alerts might not work, but Umrah features will work fine

### If chatbot doesn't respond:
- Check browser console (F12) for errors
- Make sure server is running on port 8000
- Try the curl commands above to test directly

## What to Look For

✅ **Good Response:**
- Detailed information
- Multiple sections (flights, hotels, etc.)
- Proper language formatting
- Numbers and prices

❌ **Bad Response:**
- "I don't understand"
- Generic responses
- Errors in console

## Need Help?

If something doesn't work:
1. Check server logs
2. Check browser console (F12)
3. Try curl commands to test API directly

