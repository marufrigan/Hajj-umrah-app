# How to Start the Server - Simple Steps

## Step 1: Open Terminal
Press `Cmd + Space`, type "Terminal", press Enter

## Step 2: Go to Backend Folder
Copy and paste this command:
```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
```

## Step 3: Start Server
Copy and paste this command:
```bash
python3 run.py
```

## Step 4: Wait for This Message
You should see:
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Keep this terminal window open!** Don't close it.

## Step 5: Test the Chatbot

### Option A: Use the Website
1. Open `test_chatbot.html` in your browser
2. Type: `সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে`
3. Click Send

### Option B: Use Terminal (Correct Command)
```bash
curl -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "সেপ্টেম্বরে উমরাহ যেতে কত খরচ হবে বাংলাদেশ থেকে", "language": "bn"}'
```

**Note:** Make sure there's only ONE "curl -X POST" at the beginning!

## Troubleshooting

### If you see "ModuleNotFoundError":
```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
python3 -m pip install fastapi uvicorn httpx beautifulsoup4 sqlalchemy pydantic langdetect
python3 run.py
```

### If port 8000 is already in use:
```bash
lsof -ti :8000 | xargs kill -9
python3 run.py
```

### If server won't start:
Check the error message in terminal and let me know what it says!

