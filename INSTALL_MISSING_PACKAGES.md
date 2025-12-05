# Installing Missing Packages

## Current Error
```
ModuleNotFoundError: No module named 'numpy'
```

## Quick Fix

In your terminal (where you see the error), the server should auto-restart after packages are installed. But if it doesn't, press `Ctrl + C` and run:

```bash
pip install numpy opencv-python easyocr deep-translator
python3 run.py
```

## All Packages That Might Be Needed

If you see more errors, install all at once:

```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
source venv/bin/activate
pip install -r requirements.txt
python3 run.py
```

This installs everything from requirements.txt.

