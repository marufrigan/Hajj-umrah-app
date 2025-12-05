# Install All Packages - Complete Fix

## The Problem
The server won't start because many Python packages are missing.

## Complete Solution

Run these commands **one by one** in Terminal:

```bash
# 1. Go to backend folder
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"

# 2. Install ALL packages from requirements.txt
python3 -m pip install -r requirements.txt

# 3. If that doesn't work, install individually:
python3 -m pip install fastapi uvicorn sqlalchemy pydantic
python3 -m pip install 'python-jose[cryptography]' bcrypt passlib
python3 -m pip install httpx beautifulsoup4 python-dotenv
python3 -m pip install apscheduler langdetect python-multipart

# 4. Start the server
python3 run.py
```

## Wait for This Message:
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## Then Test:
1. Open `test_chatbot.html` in browser
2. Type: `umrah kivabe korbo`
3. Click Send

## If Still Having Issues:

Check which packages are missing:
```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
python3 -c "import fastapi, uvicorn, sqlalchemy, pydantic, jose, bcrypt, httpx, bs4; print('All packages OK')"
```

If you see "ModuleNotFoundError", install that specific package.

