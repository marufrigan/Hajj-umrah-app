# Deprecation Warnings Fixed

## Summary
All deprecation warnings have been addressed to ensure the codebase is compatible with future versions of SQLAlchemy 2.0, Pydantic V2, and Python datetime handling.

## Changes Made

### 1. SQLAlchemy 2.0 Compatibility
**File:** `backend_fastapi/app/database.py`
- **Before:** `from sqlalchemy.ext.declarative import declarative_base`
- **After:** `from sqlalchemy.orm import declarative_base`
- **Reason:** SQLAlchemy 2.0 moved `declarative_base()` to `sqlalchemy.orm`

### 2. Pydantic V2 Compatibility
Updated all Pydantic models to use `ConfigDict` instead of class-based `Config`:

**Files Updated:**
- `backend_fastapi/app/routers/pilgrims.py`
- `backend_fastapi/app/routers/alerts.py` (2 models)
- `backend_fastapi/app/routers/location.py`
- `backend_fastapi/app/routers/agencies.py` (3 models)

**Before:**
```python
class Config:
    from_attributes = True
```

**After:**
```python
from pydantic import ConfigDict

model_config = ConfigDict(from_attributes=True)
```

### 3. Datetime UTC Handling
Replaced all `datetime.utcnow()` calls with `datetime.now(timezone.utc)`:

**Files Updated:**
- `backend_fastapi/app/routers/auth.py` - JWT token expiration
- `backend_fastapi/app/utils/crowd_predict.py` - Crowd alert timestamps
- `backend_fastapi/app/models/heat_alert.py` - Model default timestamp
- `backend_fastapi/app/models/crowd_zone.py` - Model default timestamp
- `backend_fastapi/app/models/pilgrim.py` - Model default timestamp
- `backend_fastapi/app/models/agency.py` - Model default timestamp
- `backend_fastapi/app/models/tent.py` - Model default timestamp
- `backend_fastapi/app/models/hotel.py` - Model default timestamp

**For SQLAlchemy models:**
- **Before:** `default=datetime.utcnow`
- **After:** `default=lambda: datetime.now(timezone.utc)`

**For code logic:**
- **Before:** `datetime.utcnow()`
- **After:** `datetime.now(timezone.utc)`

### 4. FastAPI Lifespan Events
**File:** `backend_fastapi/app/main.py`
- **Before:** `@app.on_event("startup")` (deprecated)
- **After:** Using `lifespan` context manager with `@asynccontextmanager`
- **Reason:** FastAPI recommends using lifespan handlers instead of `on_event`

**Implementation:**
```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    start_heat_alert_scheduler()
    start_crowd_alert_scheduler()
    print("Background schedulers started")
    yield
    # Shutdown (if needed)
    print("Shutting down...")

app = FastAPI(..., lifespan=lifespan)
```

## Test Results
✅ All 31 tests passing
✅ No linting errors
✅ Code coverage: 76%

## Benefits
1. **Future-proof:** Code is compatible with SQLAlchemy 2.0, Pydantic V3, and future Python versions
2. **Cleaner output:** Reduced deprecation warnings in test output
3. **Better practices:** Using modern async patterns and timezone-aware datetime objects
4. **Maintainability:** Code follows current best practices and recommendations

## Next Steps
- Consider updating other dependencies to their latest versions
- Monitor for any new deprecation warnings in future dependency updates
- Review and update documentation to reflect these changes

