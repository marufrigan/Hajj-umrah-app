# How to Test Umrah Package Search

## ✅ Quick Test Steps

### 1. **Open Chatbot**
- Open `test_chatbot.html` in your browser
- Make sure server is running: `cd backend_fastapi && python -m uvicorn app.main:app --reload`

### 2. **Type Your Query**

Try these examples:

**English:**
- `I want to perform umrah in september`
- `I want to perform umrah in december from bangladesh`
- `umrah package price for september month`
- `umrah cost in january from bangladesh`

**Bangla:**
- `আমি সেপ্টেম্বর মাসে উমরাহ করতে চাই`
- `ডিসেম্বর মাসে উমরাহ করার দাম কত`
- `বাংলাদেশ থেকে সেপ্টেম্বর মাসে উমরাহ`

**Banglish:**
- `september e umrah korbo`
- `umrah price september month`

### 3. **What You'll See**

The chatbot will show:
- ✈️ **Flight Details:**
  - Route (e.g., Bangladesh to Jeddah)
  - Economy & Business prices
  - Round trip cost
  - Flight duration

- 🏨 **Hotel Information:**
  - Category (3/4/5 star)
  - Distance from Haram
  - Price per night
  - Total for your stay

- 🚕 **Transportation Costs:**
  - Local taxi costs
  - Makkah to Madinah train/bus
  - Airport transfers
  - Total transportation

- 🕌 **Visiting Sites:**
  - Makkah sites (free & paid)
  - Madinah sites
  - Entry fees

- 🏢 **Agency Comparison:**
  - Multiple agency prices
  - What's included
  - Ratings

- 💰 **Total Cost:**
  - Complete breakdown
  - Recommendations

---

## 📝 Example Queries

### Basic Query:
```
I want to perform umrah in september
```

### With Country:
```
I want to perform umrah in december from bangladesh
```

### With Duration:
```
umrah package for 10 days in september
```

### With Hotel Type:
```
5 star hotel umrah package in september
```

### Complete Query:
```
I want to perform umrah in september from bangladesh for 7 days with 4 star hotel
```

---

## 🎯 What Gets Extracted

The system automatically extracts:
- ✅ **Month** (september, december, january, etc.)
- ✅ **Country** (bangladesh, india, pakistan)
- ✅ **Duration** (default: 7 days)
- ✅ **Hotel Category** (default: 4 star)

---

## 🔍 Testing Different Months

Try these months:
- `september`
- `october`
- `november`
- `december`
- `january`
- `february`
- `ramadan`
- `hajj`

**Note:** Peak seasons (Ramadan, Hajj, July-August) show higher prices!

---

## 🌍 Testing Different Countries

Try:
- `from bangladesh`
- `from india`
- `from pakistan`

Each country has different flight prices!

---

## 💡 Tips

1. **Be specific:** Include month and country for best results
2. **Try different months:** See how prices change
3. **Compare:** Ask for different hotel categories
4. **Check duration:** Try 7, 10, or 14 days

---

## 🐛 If It Doesn't Work

1. **Check server is running:**
   ```bash
   cd backend_fastapi
   python -m uvicorn app.main:app --reload
   ```

2. **Check browser console** for errors

3. **Try simpler query:** Just "umrah price september"

4. **Check intent:** The response should show `intent: umrah_price`

---

## 📊 Expected Response Format

You should see something like:

```
📊 Complete Umrah Package Information for September (from Bangladesh):

✈️ Flight Information:
   • Route: Bangladesh to Jeddah/Madinah
   • Economy: $600 (Round trip: $1200)
   • Business: $1200
   • Duration: 6h 30m

🏨 Hotel Information:
   • Category: 4 Star Hotel
   • Distance from Haram: 500m-1km
   • Per night: $80
   • Total for 7 nights: $560

🚕 Transportation Costs:
   • Local taxi: $XX
   • Makkah-Madinah train: $50
   • Airport transfers: $60
   • Total: $XXX

🕌 Visiting Sites:
   • Makkah: X sites
   • Madinah: X sites
   • Entry fees: $10

🏢 Agency Comparison:
   1. Al-Hijrah Tours: $1600
   2. Al-Makkah Travel: $2500
   3. Biman Bangladesh Umrah: $1800

💰 Total Estimated Cost: $XXXX

💡 Recommendations:
   • Compare at least 3-4 agencies before booking
   • Check visa requirements for your country
   • Book flights 2-3 months in advance
```

---

**Ready to test? Open the chatbot and try it!** 🚀

