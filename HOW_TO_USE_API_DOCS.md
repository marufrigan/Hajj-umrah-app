# 📖 How to Use the API Documentation Page

## What is This Page?

This is the **API Documentation** page (also called Swagger UI). It's like a **testing playground** where you can:
- See all available features
- Test each feature directly
- See what data to send
- See what responses you'll get

**Think of it as:** A menu + testing tool combined!

---

## 🎯 Simple Explanation

### What You're Looking At:

1. **Top Section:** 
   - "Hajj/Umrah Assistant API" = Your app's name
   - "1.0.0" = Version number
   - "Authorize" button = For protected features (login first)

2. **Left Side - Categories:**
   - **Authentication** = Login/Register
   - **Agency Management** = Manage agencies
   - **Pilgrim Management** = Manage pilgrims
   - **Location & Navigation** = Find locations
   - **Chatbot** = Talk to the AI assistant ⭐
   - **Alerts** = Heat and crowd warnings

3. **Each Feature Has:**
   - **POST** = Send data (create something)
   - **GET** = Get data (read something)

---

## 🤖 How to Test the Chatbot (Easiest!)

### Step 1: Find the Chatbot Section
Scroll down to find **"Chatbot"** section

### Step 2: Click on "POST /chatbot/message"
You'll see it expand with details

### Step 3: Click "Try it out" Button
This makes the form editable

### Step 4: Edit the Request Body
You'll see a box with this:
```json
{
  "message": "string",
  "language": "string",
  "pilgrim_id": "string"
}
```

**Replace it with:**
```json
{
  "message": "where is king fahad gate 27",
  "language": null,
  "pilgrim_id": null
}
```

**Or try:**
```json
{
  "message": "is tawaf area crowded?",
  "language": null,
  "pilgrim_id": null
}
```

### Step 5: Click "Execute" Button
This sends your question to the chatbot

### Step 6: See the Response!
Scroll down to see:
- **Response body** = The chatbot's answer
- **detected_language** = What language it detected
- **intent** = What type of question it understood

---

## 📝 Example: Testing Step-by-Step

### Example 1: Ask About Location

1. **Request Body:**
```json
{
  "message": "where is king fahad gate 27",
  "language": null
}
```

2. **Click "Execute"**

3. **Response:**
```json
{
  "response": "King Fahad Gate 27 is located on the northern side...",
  "detected_language": "en",
  "intent": "find_location"
}
```

✅ **Success!** The chatbot answered your question!

---

### Example 2: Ask About Crowd

1. **Request Body:**
```json
{
  "message": "is tawaf area crowded?",
  "language": null
}
```

2. **Click "Execute"**

3. **Response:**
```json
{
  "response": "⚠️ Caution: Tawaf area is moderately crowded (density: 56%)...",
  "detected_language": "en",
  "intent": "crowd_status"
}
```

✅ **Success!** You got real-time crowd data!

---

## 🌍 Test Different Languages

### English:
```json
{"message": "Where can I find water?", "language": null}
```

### Bangla (বাংলা):
```json
{"message": "পানি কোথায় পাবো?", "language": null}
```

### Arabic (العربية):
```json
{"message": "أين يمكنني العثور على الماء؟", "language": null}
```

### Urdu (اردو):
```json
{"message": "میں پانی کہاں سے حاصل کر سکتا ہوں؟", "language": null}
```

---

## 🧪 Other Quick Tests

### Test Health Check
1. Find **"GET /health"**
2. Click "Try it out"
3. Click "Execute"
4. See: `{"status": "healthy"}`

### Test Root Endpoint
1. Find **"GET /"**
2. Click "Try it out"
3. Click "Execute"
4. See API information

### Test Crowd Alerts
1. Find **"GET /alerts/crowd"**
2. Click "Try it out"
3. Click "Execute"
4. See list of crowd alerts

---

## 🎯 What Each Section Does

### 🔐 Authentication
- **Register Agency:** Create a new agency account
- **Login:** Sign in to get access token

### 🏢 Agency Management
- **Upload Tent:** Add tent location
- **Upload Hotel:** Add hotel location
- **Get Pilgrims:** See all pilgrims
- **Get Tents:** See all tents
- **Get Hotels:** See all hotels

### 👤 Pilgrim Management
- **Register Pilgrim:** Add a new pilgrim
- **Get Pilgrim:** Get pilgrim info by ID
- **Get Pilgrim By Phone:** Find pilgrim by phone number

### 📍 Location & Navigation
- **Get Tent Location:** Find where a tent is
- **Get Hotel Location:** Find where a hotel is

### 🤖 Chatbot ⭐ (Most Important!)
- **Process Message:** Talk to the AI assistant
- Supports 4 languages
- Answers questions about locations, crowd, rituals, etc.

### ⚠️ Alerts
- **Get Heat Alerts:** See temperature warnings
- **Get Crowd Alerts:** See crowd density warnings
- **Send Alert Push:** Send push notifications

---

## 💡 Tips

1. **Always click "Try it out" first** - This makes the form editable

2. **Use "null" for optional fields** - Like `"language": null` means auto-detect

3. **Click "Clear" to reset** - If you want to start over

4. **Check "Response body"** - This shows the actual answer

5. **Look at "Code"** - 200 = success, 400/500 = error

---

## 🐛 Common Issues

### Problem: "422 Validation Error"
**Solution:** Make sure your JSON is correct. Check for:
- Missing commas
- Wrong quotes (use double quotes `"`)
- Extra commas at the end

### Problem: "401 Unauthorized"
**Solution:** You need to login first. Click "Authorize" button and enter your token.

### Problem: Response shows "I'm sorry, I didn't understand"
**Solution:** This is normal for unclear questions. Try:
- "where is king fahad gate 27"
- "is tawaf area crowded?"
- "how do I perform tawaf?"

---

## 🎉 Quick Test Checklist

- [ ] Can see the API docs page
- [ ] Can click "Try it out" on chatbot
- [ ] Can enter a message
- [ ] Can click "Execute"
- [ ] Can see a response
- [ ] Response makes sense
- [ ] Can test in different languages

---

## 🚀 Even Easier: Use the Test Page!

Instead of using the API docs, you can use the **interactive test page**:

1. Open `test_chatbot.html` in your browser
2. Type your question
3. Click "Send"
4. See the response immediately!

**Much simpler!** No need to edit JSON or click multiple buttons.

---

## 📚 Summary

**What is this page?**
- API Documentation = Testing playground for your app

**What can you do?**
- Test all features
- See how they work
- Try different inputs
- See responses

**Easiest way to test chatbot:**
1. Find "POST /chatbot/message"
2. Click "Try it out"
3. Enter: `{"message": "where is king fahad gate 27", "language": null}`
4. Click "Execute"
5. See the answer!

**Or use:** `test_chatbot.html` (much easier!)

---

**Need help?** The chatbot is ready to answer your questions! Just ask! 🚀

