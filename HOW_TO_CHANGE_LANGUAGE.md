# 🌍 How to Change Chatbot Language

## Quick Answer

To get responses in a specific language, set the `"language"` field:

### English (en)
```json
{
  "message": "where is king fahad gate 27",
  "language": "en"
}
```

### Bangla (bn) - বাংলা
```json
{
  "message": "where is king fahad gate 27",
  "language": "bn"
}
```

### Arabic (ar) - العربية
```json
{
  "message": "where is king fahad gate 27",
  "language": "ar"
}
```

### Urdu (ur) - اردو
```json
{
  "message": "where is king fahad gate 27",
  "language": "ur"
}
```

### Auto-Detect (null)
```json
{
  "message": "where is king fahad gate 27",
  "language": null
}
```
This will detect the language from your message automatically.

---

## 📝 Language Codes

| Language | Code | Example |
|----------|------|---------|
| English | `"en"` | "where is king fahad gate 27" |
| Bangla | `"bn"` | "কিং ফাহাদ গেট ২৭ কোথায়" |
| Arabic | `"ar"` | "أين بوابة الملك فهد 27" |
| Urdu | `"ur"` | "کنگ فہد گیٹ 27 کہاں ہے" |

---

## 🧪 Test Examples

### Example 1: English Response
**Request:**
```json
{
  "message": "where is king fahad gate 27",
  "language": "en"
}
```

**Response:**
```json
{
  "response": "King Fahad Gate 27 is located on the northern side...",
  "detected_language": "en",
  "intent": "find_location"
}
```

### Example 2: Bangla Response
**Request:**
```json
{
  "message": "where is king fahad gate 27",
  "language": "bn"
}
```

**Response:**
```json
{
  "response": "কিং ফাহাদ গেট ২৭ মসজিদুল হারামের উত্তর দিকে অবস্থিত...",
  "detected_language": "bn",
  "intent": "find_location"
}
```

### Example 3: Arabic Response
**Request:**
```json
{
  "message": "where is king fahad gate 27",
  "language": "ar"
}
```

**Response:**
```json
{
  "response": "بوابة الملك فهد 27 تقع على الجانب الشمالي...",
  "detected_language": "ar",
  "intent": "find_location"
}
```

---

## 🔴 Live Crowd Data

### How to Get Live Crowd Data

#### Method 1: Via Chatbot
Ask the chatbot about crowd status:

**English:**
```json
{
  "message": "is tawaf area crowded?",
  "language": "en"
}
```

**Bangla:**
```json
{
  "message": "তাওয়াফ এলাকায় ভিড় আছে?",
  "language": "bn"
}
```

**Arabic:**
```json
{
  "message": "هل منطقة الطواف مزدحمة؟",
  "language": "ar"
}
```

#### Method 2: Direct API Call
```bash
curl http://localhost:8000/alerts/crowd
```

**Response:**
```json
[
  {
    "id": "...",
    "zone_name": "Tawaf",
    "density_score": 0.56,
    "gps_lat": 21.4225,
    "gps_lng": 39.8262,
    "timestamp": "2025-12-05T18:46:49",
    "message": "⚠️ Caution: Tawaf area is moderately crowded..."
  }
]
```

---

## 🎯 Step-by-Step: Change Language in API Docs

### Step 1: Go to Chatbot Section
1. Open: http://localhost:8000/docs
2. Scroll to **"Chatbot"** section
3. Click **"POST /chatbot/message"**

### Step 2: Click "Try it out"

### Step 3: Edit Request Body
Change from:
```json
{
  "message": "string",
  "language": "string",
  "pilgrim_id": "string"
}
```

To (for Bangla):
```json
{
  "message": "where is king fahad gate 27",
  "language": "bn",
  "pilgrim_id": null
}
```

Or (for Arabic):
```json
{
  "message": "where is king fahad gate 27",
  "language": "ar",
  "pilgrim_id": null
}
```

### Step 4: Click "Execute"

### Step 5: See Response in Your Language!
The response will be in the language you specified!

---

## 🌍 Test All Languages

### Test in English:
```json
{"message": "is tawaf area crowded?", "language": "en"}
```

### Test in Bangla:
```json
{"message": "তাওয়াফ এলাকায় ভিড় আছে?", "language": "bn"}
```

### Test in Arabic:
```json
{"message": "هل منطقة الطواف مزدحمة؟", "language": "ar"}
```

### Test in Urdu:
```json
{"message": "کیا طواف کا علاقہ بھیڑ ہے؟", "language": "ur"}
```

---

## 🔴 Live Crowd Data Examples

### Get Crowd Status in English:
```json
{
  "message": "is tawaf area crowded?",
  "language": "en"
}
```

**Response:**
```
⚠️ Caution: Tawaf area is moderately crowded (density: 56%). 
You may experience some delays.
```

### Get Crowd Status in Bangla:
```json
{
  "message": "তাওয়াফ এলাকায় ভিড় আছে?",
  "language": "bn"
}
```

**Response:**
```
⚠️ সতর্কতা: তাওয়াফ এলাকায় বর্তমানে মাঝারি ভিড় (ঘনত্ব: 56%)। 
কিছু বিলম্ব হতে পারে।
```

### Get Crowd Status in Arabic:
```json
{
  "message": "هل منطقة الطواف مزدحمة؟",
  "language": "ar"
}
```

**Response:**
```
⚠️ حذر: منطقة الطواف مزدحمة بشكل معتدل الآن (الكثافة: 56%). 
قد تواجه بعض التأخير.
```

---

## 📊 Understanding Crowd Data

### Density Scores:
- **0-50%** = Not crowded ✅ Good time to visit
- **50-70%** = Moderately crowded ⚠️ May experience delays
- **70-100%** = Very crowded 🚨 Wait or come back later

### Zones Monitored:
- **Tawaf** - Kaaba area
- **Jamarat** - Stoning area
- **Safa_Marwa** - Walking area
- **Arafat** - Mount Arafat

### Update Frequency:
- Data updates every **15 minutes**
- Always shows latest available data

---

## 🎯 Quick Test Commands

### Test Language Change:
```bash
# English
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "where is king fahad gate 27", "language": "en"}'

# Bangla
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "where is king fahad gate 27", "language": "bn"}'

# Arabic
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "where is king fahad gate 27", "language": "ar"}'
```

### Test Live Crowd Data:
```bash
# Via Chatbot
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "is tawaf area crowded?", "language": "en"}'

# Direct API
curl http://localhost:8000/alerts/crowd
```

---

## 💡 Tips

1. **Set language explicitly** - Use `"language": "bn"` to force Bangla response
2. **Use null for auto-detect** - Use `"language": null` to auto-detect from message
3. **Ask about crowd** - Use questions like "is [area] crowded?"
4. **Check direct API** - Use `/alerts/crowd` for raw data

---

## ✅ Summary

**To change language:**
- Set `"language": "bn"` for Bangla
- Set `"language": "ar"` for Arabic
- Set `"language": "ur"` for Urdu
- Set `"language": "en"` for English
- Set `"language": null` for auto-detect

**To get live crowd data:**
- Ask: "is tawaf area crowded?"
- Or use: `curl http://localhost:8000/alerts/crowd`
- Data updates every 15 minutes

**Try it now!** Change the language and see the response in your preferred language! 🚀

