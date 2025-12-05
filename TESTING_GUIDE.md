# Testing Guide - Hajj/Umrah Assistant App

## Overview

This guide covers testing strategies for the backend API, Flutter mobile app, and integration testing.

## Table of Contents

1. [Backend API Testing](#backend-api-testing)
2. [Flutter App Testing](#flutter-app-testing)
3. [Integration Testing](#integration-testing)
4. [Manual Testing Checklist](#manual-testing-checklist)
5. [Test Data Setup](#test-data-setup)

---

## Backend API Testing

### Prerequisites

```bash
cd backend_fastapi
pip install pytest pytest-asyncio httpx
```

### Running Backend Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run with verbose output
pytest -v
```

### Test Structure

```
backend_fastapi/
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Test fixtures
│   ├── test_auth.py         # Authentication tests
│   ├── test_agencies.py     # Agency management tests
│   ├── test_pilgrims.py     # Pilgrim management tests
│   ├── test_chatbot.py      # Chatbot tests
│   ├── test_location.py     # Location tests
│   └── test_alerts.py       # Alerts tests
```

---

## Flutter App Testing

### Prerequisites

```bash
cd app_flutter
flutter pub get
```

### Running Flutter Tests

```bash
# Run all tests
flutter test

# Run specific test file
flutter test test/services/api_service_test.dart

# Run with coverage
flutter test --coverage
```

### Test Structure

```
app_flutter/
├── test/
│   ├── services/
│   │   ├── api_service_test.dart
│   │   └── firebase_service_test.dart
│   ├── providers/
│   │   ├── language_provider_test.dart
│   │   └── pilgrim_provider_test.dart
│   └── screens/
│       └── home_screen_test.dart
```

---

## Integration Testing

### API Integration Tests

Test the complete flow from mobile app to backend:

1. Register a pilgrim
2. Get tent location
3. Send chatbot message
4. Check alerts

### End-to-End Testing

1. Agency registers and logs in
2. Agency uploads tent/hotel
3. Pilgrim registers via app
4. Pilgrim uses navigation
5. Pilgrim receives alerts

---

## Manual Testing Checklist

### Backend API

- [ ] Health check endpoint works
- [ ] Agency registration
- [ ] Agency login
- [ ] Upload tent location
- [ ] Upload hotel location
- [ ] Register pilgrim
- [ ] Get tent location
- [ ] Get hotel location
- [ ] Chatbot message processing
- [ ] Heat alerts endpoint
- [ ] Crowd alerts endpoint

### Flutter App

- [ ] App launches successfully
- [ ] Language selection works
- [ ] Home screen displays correctly
- [ ] Navigation to tent works
- [ ] Navigation to hotel works
- [ ] Chatbot sends/receives messages
- [ ] Emergency screen displays
- [ ] Ritual guide displays
- [ ] Settings screen works
- [ ] Push notifications received

### Admin Portal

- [ ] Agency registration form works
- [ ] Login works
- [ ] Upload tent form works
- [ ] Upload hotel form works
- [ ] Pilgrims list displays
- [ ] Tab switching works

---

## Test Data Setup

See `scripts/test_data.sql` for sample test data.

---

## Performance Testing

### Backend

- Test API response times
- Test database query performance
- Test concurrent requests

### Mobile App

- Test app startup time
- Test screen navigation speed
- Test map loading performance

---

## Security Testing

- [ ] JWT token validation
- [ ] Password hashing
- [ ] SQL injection prevention
- [ ] CORS configuration
- [ ] Input validation

---

## Next Steps

1. Set up CI/CD pipeline
2. Add automated test runs
3. Set up test coverage reporting
4. Add performance benchmarks

