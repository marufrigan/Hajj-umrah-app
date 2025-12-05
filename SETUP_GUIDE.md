# Setup Guide - Hajj/Umrah Assistant App

## Prerequisites

1. **Python 3.9+** installed
2. **PostgreSQL** installed and running
3. **Flutter SDK** installed (for mobile app)
4. **Node.js** (optional, for serving admin portal)
5. **Firebase Account** (for push notifications)
6. **Google Maps API Key** (for navigation)
7. **OpenWeatherMap API Key** (for heat alerts)

## Step-by-Step Setup

### 1. Database Setup

```bash
# Create PostgreSQL database
createdb hajj_umrah_db

# Or using psql
psql -U postgres
CREATE DATABASE hajj_umrah_db;
\q

# Run initialization script
psql -U postgres -d hajj_umrah_db -f scripts/init_db.sql
```

### 2. Backend Setup

```bash
cd backend_fastapi

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env file with your settings:
# - DATABASE_URL=postgresql://user:password@localhost:5432/hajj_umrah_db
# - SECRET_KEY=your-secret-key-here
# - OPENWEATHER_API_KEY=your-openweather-api-key
# - FIREBASE_CREDENTIALS_PATH=path/to/firebase-credentials.json

# Run migrations (tables will be created automatically by SQLAlchemy)
# Or run the SQL script manually

# Start backend server
python -m app.main
# Or
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`
API docs at: `http://localhost:8000/docs`

### 3. Firebase Setup

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project
3. Enable Cloud Messaging
4. Download service account credentials JSON
5. Save as `firebase-credentials.json` in `backend_fastapi/` directory
6. Update `FIREBASE_CREDENTIALS_PATH` in `.env`

### 4. Flutter App Setup

```bash
cd app_flutter

# Install dependencies
flutter pub get

# For Android:
# 1. Add google-services.json to android/app/
# 2. Update android/app/build.gradle with Google Services plugin
# 3. Add Google Maps API key to android/app/src/main/AndroidManifest.xml

# For iOS:
# 1. Add GoogleService-Info.plist to ios/Runner/
# 2. Update ios/Runner/Info.plist with Google Maps API key

# Update API URL in lib/services/api_service.dart
# Change baseUrl to your backend URL (e.g., 'http://10.0.2.2:8000' for Android emulator)

# Run app
flutter run
```

### 5. Admin Portal Setup

```bash
cd admin_portal

# Option 1: Open directly in browser
# Open index.html in your web browser

# Option 2: Serve with Python
python -m http.server 8080
# Then open http://localhost:8080

# Option 3: Serve with Node.js
npx http-server -p 8080

# Update API URL in app.js if backend is not on localhost:8000
```

### 6. API Keys Setup

#### Google Maps API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable Maps SDK for Android and iOS
4. Create API key
5. Add to Flutter app:
   - Android: `android/app/src/main/AndroidManifest.xml`
   - iOS: `ios/Runner/AppDelegate.swift`

#### OpenWeatherMap API Key

1. Sign up at [OpenWeatherMap](https://openweathermap.org/api)
2. Get free API key
3. Add to backend `.env` file as `OPENWEATHER_API_KEY`

## Testing the Setup

### Test Backend

```bash
# Check if server is running
curl http://localhost:8000/health

# Test API docs
# Open http://localhost:8000/docs in browser
```

### Test Database

```bash
psql -U postgres -d hajj_umrah_db
\dt  # List tables
SELECT * FROM agencies;
\q
```

### Test Flutter App

1. Run `flutter doctor` to check setup
2. Connect device or start emulator
3. Run `flutter run`
4. Test language selection
5. Test navigation features

### Test Admin Portal

1. Open admin portal in browser
2. Register a new agency
3. Login with agency credentials
4. Upload a tent location
5. Upload a hotel location
6. View pilgrims list

## Common Issues

### Database Connection Error

- Check PostgreSQL is running: `pg_isready`
- Verify DATABASE_URL in .env
- Check database exists: `psql -l | grep hajj_umrah_db`

### Firebase Not Working

- Verify firebase-credentials.json path
- Check Firebase project has Cloud Messaging enabled
- Verify service account has proper permissions

### Flutter Build Errors

- Run `flutter clean`
- Run `flutter pub get`
- Check Flutter version: `flutter --version`
- Ensure all dependencies are compatible

### API Connection Issues

- Check backend is running
- Verify CORS settings in backend
- For Android emulator, use `10.0.2.2` instead of `localhost`
- Check firewall settings

## Production Deployment

### Backend

1. Use production database (not localhost)
2. Set strong SECRET_KEY
3. Configure proper CORS origins
4. Use production WSGI server (Gunicorn + Nginx)
5. Set up SSL certificates

### Flutter App

1. Build release APK/IPA
2. Configure production API URL
3. Set up proper Firebase project
4. Test on real devices

### Admin Portal

1. Deploy to web server
2. Configure HTTPS
3. Update API URL to production backend

## Support

For issues or questions:
1. Check logs in backend console
2. Check Flutter debug console
3. Review database connection
4. Verify all API keys are set correctly

