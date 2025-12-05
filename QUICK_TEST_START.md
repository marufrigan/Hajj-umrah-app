# Quick Test Start Guide

## Backend API Testing (FastAPI)

### 1. Install Test Dependencies

```bash
cd backend_fastapi
pip install -r requirements.txt
```

### 2. Run All Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage report
pytest --cov=app --cov-report=html
```

### 3. Run Specific Test Files

```bash
# Test authentication
pytest tests/test_auth.py -v

# Test agencies
pytest tests/test_agencies.py -v

# Test pilgrims
pytest tests/test_pilgrims.py -v

# Test chatbot
pytest tests/test_chatbot.py -v

# Test location
pytest tests/test_location.py -v

# Test alerts
pytest tests/test_alerts.py -v
```

### 4. View Coverage Report

After running with coverage:
```bash
# HTML report will be in htmlcov/index.html
open htmlcov/index.html  # macOS
# or
xdg-open htmlcov/index.html  # Linux
```

---

## Flutter App Testing

### 1. Run All Tests

```bash
cd app_flutter
flutter test
```

### 2. Run Specific Tests

```bash
# Test providers
flutter test test/providers/

# Test services
flutter test test/services/

# Run with coverage
flutter test --coverage
```

### 3. View Coverage

```bash
# Coverage file will be in coverage/lcov.info
# Use a tool like lcov or genhtml to view
```

---

## Manual Testing with Test Data

### 1. Load Test Data

```bash
# Connect to database
psql -U postgres -d hajj_umrah_db

# Run test data script
\i scripts/test_data.sql
```

### 2. Test Credentials

**Agency Login:**
- Email: `test@hajjagency.com`
- Password: `testpass123`

**Test Pilgrims:**
- Phone: `+8801712345678` (Ahmed Rahman)
- Phone: `+8801712345679` (Fatima Begum)
- Phone: `+8801712345680` (Mohammed Ali)

### 3. Test API Endpoints

```bash
# Health check
curl http://localhost:8000/health

# Register agency
curl -X POST http://localhost:8000/auth/registerAgency \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Agency",
    "contact_person": "Test",
    "phone": "+1234567890",
    "email": "test@test.com",
    "password": "test123"
  }'

# Login
curl -X POST http://localhost:8000/auth/login \
  -d "username=test@hajjagency.com&password=testpass123"

# Test chatbot
curl -X POST http://localhost:8000/chatbot/message \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Where is my tent?",
    "language": "en"
  }'
```

---

## Integration Testing

### Test Complete Flow

1. **Start Backend**
   ```bash
   cd backend_fastapi
   python run.py
   ```

2. **Load Test Data**
   ```bash
   psql -d hajj_umrah_db -f scripts/test_data.sql
   ```

3. **Test Admin Portal**
   - Open `admin_portal/index.html`
   - Login with test credentials
   - Upload a tent
   - Upload a hotel

4. **Test Mobile App**
   - Run Flutter app
   - Register a pilgrim
   - Test navigation
   - Test chatbot
   - Test alerts

---

## Common Test Issues

### Backend Tests

**Issue:** Database connection errors
- **Solution:** Tests use in-memory SQLite, no setup needed

**Issue:** Import errors
- **Solution:** Make sure you're in the `backend_fastapi` directory

**Issue:** Fixture errors
- **Solution:** Check that `conftest.py` is in the `tests/` directory

### Flutter Tests

**Issue:** Package not found
- **Solution:** Run `flutter pub get` first

**Issue:** Test failures
- **Solution:** Check that all dependencies are installed

---

## Next Steps

1. ✅ Run all backend tests
2. ✅ Run all Flutter tests
3. ✅ Load test data
4. ✅ Test manually using checklist
5. ✅ Check coverage reports
6. ✅ Fix any failing tests
7. ✅ Document test results

---

## Test Coverage Goals

- Backend API: > 80% coverage
- Flutter App: > 70% coverage
- Critical paths: 100% coverage

---

## Continuous Testing

For development, run tests in watch mode:

```bash
# Backend (requires pytest-watch)
pip install pytest-watch
ptw

# Flutter
flutter test --watch
```

