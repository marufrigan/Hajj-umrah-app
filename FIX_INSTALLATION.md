# Fix: ModuleNotFoundError - uvicorn

You're getting this error because Python dependencies aren't installed yet. Let's fix it!

## Quick Fix (Choose One Method)

### Method 1: Install Directly (Simplest)

```bash
# Make sure you're in the backend_fastapi folder
cd backend_fastapi

# Install all dependencies
pip3 install -r requirements.txt
```

Then try running again:
```bash
python3 run.py
```

---

### Method 2: Use Virtual Environment (Recommended)

This keeps your project dependencies separate from other Python projects.

```bash
# Navigate to backend folder
cd backend_fastapi

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Now run the server
python run.py
```

**Note:** After activating virtual environment, your terminal prompt will show `(venv)` at the beginning.

---

## Step-by-Step Instructions

### Step 1: Check Your Current Location

```bash
pwd
```

You should be in: `/Users/maruffarhan/Desktop/untitled folder/backend_fastapi`

If not, navigate there:
```bash
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"
```

### Step 2: Install Dependencies

```bash
# Install all required packages
pip3 install -r requirements.txt
```

This will install:
- fastapi
- uvicorn
- sqlalchemy
- psycopg2-binary
- and all other dependencies

**Wait for it to finish** - it may take 1-2 minutes.

### Step 3: Verify Installation

```bash
# Check if uvicorn is installed
pip3 show uvicorn
```

You should see information about uvicorn package.

### Step 4: Run the Server

```bash
python3 run.py
```

You should now see:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

---

## If You Still Get Errors

### Error: "pip3: command not found"

**Solution:** Use `pip` instead of `pip3`:
```bash
pip install -r requirements.txt
python run.py
```

### Error: "Permission denied"

**Solution:** Use `--user` flag:
```bash
pip3 install --user -r requirements.txt
```

Or use `sudo` (not recommended, but works):
```bash
sudo pip3 install -r requirements.txt
```

### Error: "No module named 'psycopg2'"

**Solution:** This is normal on macOS. Install PostgreSQL first:
```bash
# On macOS with Homebrew:
brew install postgresql

# Then install Python package:
pip3 install psycopg2-binary
```

### Error: "Could not find a version that satisfies the requirement"

**Solution:** Update pip first:
```bash
pip3 install --upgrade pip
pip3 install -r requirements.txt
```

---

## Complete Installation Script

Copy and paste this entire block into your terminal:

```bash
# Navigate to backend folder
cd "/Users/maruffarhan/Desktop/untitled folder/backend_fastapi"

# Create virtual environment (optional but recommended)
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt

# Verify installation
pip show uvicorn

# Run the server
python run.py
```

---

## What Each Command Does

- `cd` - Changes directory (navigates to folder)
- `python3 -m venv venv` - Creates virtual environment
- `source venv/bin/activate` - Activates virtual environment
- `pip install -r requirements.txt` - Installs all packages listed in requirements.txt
- `python run.py` - Runs the FastAPI server

---

## Success Indicators

✅ **Installation successful if you see:**
- Packages downloading and installing
- "Successfully installed..." messages
- No error messages

✅ **Server running if you see:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

---

## Next Steps After Installation

Once the server is running:

1. **Open browser:** Go to `http://localhost:8000/docs`
2. **Test health check:** Click on GET /health → Try it out → Execute
3. **You should see:** `{"status": "healthy"}`

Congratulations! Your backend is now running! 🎉

---

## Need More Help?

If you're still stuck:
1. Copy the full error message
2. Check which step failed
3. Try the troubleshooting section above
4. Make sure you're in the correct directory

Good luck! 🚀

