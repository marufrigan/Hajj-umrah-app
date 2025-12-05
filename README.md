# 🕋 Multilingual Hajj/Umrah Assistant App

A comprehensive mobile application and backend system for assisting pilgrims during Hajj and Umrah with multilingual support (Bangla, Banglish, Arabic, English, Urdu).

## 🌟 Key Features

### ✨ Latest Features (2024)

- ✅ **Live Umrah Package Search** - Real-time price scraping from airlines and agencies
- ✅ **Interactive Umrah Animation** - Step-by-step animated guide
- ✅ **Image Translation** - Arabic billboard/sign translation to Bangla
- ✅ **Budget Calculator** - Umrah savings calculator with Hadith references
- ✅ **Multilingual Chatbot** - Auto-detects language and responds accordingly
- ✅ **Live Data Scraping** - Fetches real prices from airline and agency websites

### 📱 Mobile App (Flutter)
- ✅ Multilingual UI (Bangla, Arabic, English, Urdu)
- ✅ GPS Navigation to tent/hotel
- ✅ Multilingual Chatbot
- ✅ Real-time Heat Alerts
- ✅ Crowd Density Warnings
- ✅ Emergency Help
- ✅ Ritual Step-by-step Guide
- ✅ Firebase Push Notifications

### 🚀 Backend (FastAPI)
- ✅ RESTful API
- ✅ SQLite/PostgreSQL Database
- ✅ JWT Authentication
- ✅ Language Detection (Auto-detects Bangla, Banglish, English, Arabic, Urdu)
- ✅ Intent Classification
- ✅ Automated Heat Alert System
- ✅ Automated Crowd Alert System
- ✅ Firebase Cloud Messaging Integration
- ✅ **Live Web Scraping** - Airline and agency price scraping
- ✅ **Image OCR & Translation** - Arabic text recognition and translation

### 🌐 Web Features
- ✅ **Interactive Chatbot** - `test_chatbot.html`
- ✅ **Umrah Animation** - `umrah_animation.html` (Step-by-step animated guide)
- ✅ Admin Portal for agencies

## 📁 Project Structure

```
.
├── app_flutter/          # Flutter mobile app (Android + iOS)
├── backend_fastapi/      # Python FastAPI backend
│   ├── app/
│   │   ├── routers/      # API endpoints
│   │   ├── utils/        # Utilities (language detection, scraping, etc.)
│   │   └── models/       # Database models
│   └── requirements.txt
├── admin_portal/        # Web admin portal for agencies
├── scripts/             # Database initialization scripts
├── test_chatbot.html    # Web-based chatbot interface
├── umrah_animation.html # Interactive Umrah guide animation
└── docs/                # Documentation
```

## 🚀 Quick Start

### 1. Backend Setup

```bash
# Navigate to backend
cd backend_fastapi

# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python run.py
# Or
uvicorn app.main:app --reload
```

Backend will run on `http://localhost:8000`

**API Documentation:** `http://localhost:8000/docs`

### 2. Test the Chatbot

1. **Open in browser:** `test_chatbot.html`
2. **Type messages in any language:**
   - English: "I want to perform umrah in september from bangladesh"
   - Bangla: "সেপ্টেম্বরে উমরাহ করতে চাই"
   - Banglish: "umrah korte chai september e"
   - Arabic: "أريد أداء العمرة في سبتمبر"
   - Urdu: "میں ستمبر میں عمرہ کرنا چاہتا ہوں"

### 3. View Umrah Animation

1. **Open in browser:** `umrah_animation.html`
2. **Features:**
   - Step-by-step animated guide
   - Language selection (English, Bangla, Arabic, Urdu)
   - Auto-play mode
   - Progress tracking

## 🎯 Main Features

### 💰 Umrah Package Search (LIVE DATA)

The system **actually scrapes** real-time prices from:

**Airlines:**
- Biman Bangladesh
- Saudi Airlines
- Emirates
- Air India
- PIA

**Agencies:**
- Al-Hijrah Tours
- Al-Makkah Travel
- Biman Bangladesh Umrah
- Saudi Airlines Umrah
- Al-Rajhi Tours
- Al-Haramain Tours

**Example Query:**
```
"I want to perform umrah in september from bangladesh"
```

**Response includes:**
- ✈️ Flight prices (LIVE if available)
- 🏨 Hotel costs
- 🚕 Transportation costs
- 🕌 Visiting sites information
- 🏢 Agency comparison (LIVE prices)
- 💡 Recommendations

### 🎬 Umrah Animation Guide

Interactive step-by-step guide with:
- Visual demonstrations
- Language support (4 languages)
- Auto-play mode
- Progress tracking

### 📸 Image Translation

Upload Arabic billboard/sign images to get Bangla translation:
- OCR (Arabic text recognition)
- Translation to Bangla
- Supports multiple image formats

### 💵 Budget Calculator

Calculate Umrah savings with:
- Package price analysis
- Additional expenses
- Savings recommendations
- Hadith references

## 📡 API Endpoints

### Authentication
- `POST /auth/login` - Agency login
- `POST /auth/registerAgency` - Agency registration

### Chatbot
- `POST /chatbot/message` - Send message (auto-detects language)
  - Supports: Umrah package search, Umrah guide, budget calculator, prayer imam info, crowd status

### Umrah Package Search
- Automatically triggered when user asks about Umrah prices
- Extracts: country, month, duration, hotel category
- Returns: Complete breakdown with LIVE prices

### Image Translation
- `POST /image-translator/translate` - Upload image for translation
- `POST /image-translator/translate-base64` - Translate from base64 image

### Agency Management
- `POST /agency/uploadTent` - Upload tent location
- `POST /agency/uploadHotel` - Upload hotel location
- `GET /agency/pilgrims` - Get assigned pilgrims
- `GET /agency/tents` - Get agency tents
- `GET /agency/hotels` - Get agency hotels

### Pilgrim Management
- `POST /pilgrim/register` - Register pilgrim
- `GET /pilgrim/{id}` - Get pilgrim by ID
- `GET /pilgrim/phone/{phone}` - Get pilgrim by phone

### Location & Navigation
- `GET /location/tent/{pilgrim_id}` - Get tent location
- `GET /location/hotel/{pilgrim_id}` - Get hotel location

### Alerts
- `GET /alerts/heat` - Get heat alerts
- `GET /alerts/crowd` - Get crowd alerts
- `POST /alerts/push` - Send push notification

## 🔧 Environment Variables

### Backend (.env)
```env
DATABASE_URL=sqlite:///./test.db
# Or for PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost:5432/hajj_umrah_db

SECRET_KEY=your-secret-key-here
OPENWEATHER_API_KEY=your-openweather-api-key
FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
```

## 🗄️ Database Schema

- **pilgrims** - Pilgrim information
- **agencies** - Agency accounts
- **tents** - Tent locations
- **hotels** - Hotel locations
- **heat_alerts** - Heat alert history
- **crowd_zones** - Crowd density alerts

## 🤖 Automated Systems

### Heat Alert System
- Runs every 10 minutes
- Fetches weather data from OpenWeatherMap
- Calculates heat index
- Sends push notifications when heat index > 40°C

### Crowd Alert System
- Runs every 15 minutes
- Uses time-based and density-based prediction
- Monitors key zones (Jamarat, Tawaf, Safa-Marwa, Arafat)
- Sends push notifications when density is high

## 🛠️ Technologies Used

- **Frontend**: Flutter (Dart), HTML/CSS/JavaScript
- **Backend**: Python FastAPI
- **Database**: SQLite (dev) / PostgreSQL (production)
- **Push Notifications**: Firebase Cloud Messaging
- **Maps**: Google Maps SDK
- **Web Scraping**: httpx, BeautifulSoup4
- **Image Processing**: EasyOCR, OpenCV, Pillow
- **Translation**: deep-translator
- **Language Detection**: langdetect

## 📝 Language Support

The chatbot automatically detects and responds in:
- 🇧🇩 **Bangla** (বাংলা)
- 🇧🇩 **Banglish** (Bangla written in English)
- 🇬🇧 **English**
- 🇸🇦 **Arabic** (العربية)
- 🇵🇰 **Urdu** (اردو)

## 🎨 Features in Detail

### Live Data Scraping
- Scrapes airline websites for flight prices
- Scrapes agency websites for package prices
- Shows ✅ LIVE badge when real data is found
- Falls back to estimates if scraping fails
- Processes multiple sources in parallel

### Intent Classification
Automatically detects user intent:
- `umrah_price` - Umrah package search
- `umrah_guide` - Umrah step-by-step guide
- `budget_calculator` - Budget/savings calculator
- `prayer_imam` - Prayer imam information
- `crowd_status` - Crowd density status
- `image_translation` - Image translation request

## 📚 Documentation Files

- `LIVE_DATA_IMPLEMENTATION.md` - Live scraping details
- `UMRAH_ANIMATION_GUIDE.md` - Animation guide
- `IMAGE_TRANSLATION_FEATURE.md` - Image translation docs
- `HOW_TO_TEST.md` - Testing guide

## 🧪 Testing

### Test Chatbot
```bash
# Start backend
cd backend_fastapi
python run.py

# Open test_chatbot.html in browser
```

### Test API
```bash
# Health check
curl http://localhost:8000/health

# Chatbot message
curl -X POST http://localhost:8000/chatbot/message \
  -H "Content-Type: application/json" \
  -d '{"message": "I want to perform umrah in september"}'
```

## 📦 Installation Notes

### Optional Dependencies
Some features are optional and won't break if dependencies are missing:
- **Image Translation**: Requires `easyocr`, `opencv-python`, `deep-translator`
- **Web Scraping**: Requires `httpx`, `beautifulsoup4`

The server will start even if these are missing, but those features will be disabled.

## 🤝 Contributing

This project is built for assisting pilgrims during Hajj and Umrah.

## 📄 License

This project is built for assisting pilgrims during Hajj and Umrah.

## 🆘 Support

For issues or questions, please contact the development team.

---

**Built with ❤️ for pilgrims**
# hajj-umrah-assistant
# Hajj Umrah Assistant App
