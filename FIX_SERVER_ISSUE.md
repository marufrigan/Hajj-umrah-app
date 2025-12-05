# Server Not Responding - Quick Fix

## The Problem
The server is hanging when you try to use the chatbot. This is because some packages are missing.

## Quick Fix - Run These Commands:

```bash
# 1. Go to backend folder
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"

# 2. Install missing packages
python3 -m pip install fastapi uvicorn httpx beautifulsoup4 sqlalchemy pydantic

# 3. Kill any old server
lsof -ti :8000 | xargs kill -9

# 4. Start server
python3 run.py
```

## Then Test:

1. Wait for "Application startup complete" message
2. Open `test_chatbot.html` in browser
3. Try your question again

## If Still Not Working:

The server might be using a virtual environment. Try:

```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
source venv/bin/activate  # If venv exists
pip install -r requirements.txt
python3 run.py
```

## Alternative: Test Without Server

You can test the chatbot logic directly:

```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
python3 -c "
from app.utils.umrah_guide import get_umrah_guide
print(get_umrah_guide('bn'))
"
```

This will show you the Umrah guide in Bangla without needing the server.

