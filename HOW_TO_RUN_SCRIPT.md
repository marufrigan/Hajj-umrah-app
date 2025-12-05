# 📝 Step-by-Step: How to Run the Upload Script

## 🎯 Goal
Upload your project to GitHub in 2 simple steps.

---

## ✅ STEP 1: Create Repository on GitHub (2 minutes)

### 1.1 Open Your Web Browser
- Open Safari, Chrome, or any browser
- Make sure you're logged into GitHub (username: `marufrigan`)

### 1.2 Go to Create Repository Page
- Click this link: **https://github.com/new**
- Or manually:
  1. Go to github.com
  2. Click the **"+"** icon in top right
  3. Click **"New repository"**

### 1.3 Fill in Repository Details
Fill in these fields:

- **Repository name:** `hajj-umrah-assistant`
  - Type exactly: `hajj-umrah-assistant`
  
- **Description:** `Multilingual Hajj/Umrah Assistant App with Live Package Search, Animation Guide, and Image Translation`
  - (Optional, but recommended)

- **Visibility:**
  - Choose **Public** (anyone can see)
  - OR **Private** (only you can see)

- **⚠️ IMPORTANT - DO NOT CHECK THESE:**
  - ❌ Do NOT check "Add a README file"
  - ❌ Do NOT check "Add .gitignore"
  - ❌ Do NOT check "Choose a license"
  
  (We already have these files!)

### 1.4 Create Repository
- Click the green **"Create repository"** button
- You'll see a page saying "Quick setup" - that's normal!

**✅ Step 1 Complete!** Now move to Step 2.

---

## ✅ STEP 2: Run the Upload Script (1 minute)

### 2.1 Open Terminal (Command Line)

**On Mac:**
- Press **`Cmd + Space`** (Command key + Space bar)
- Type: **`Terminal`**
- Press **Enter**

You'll see a black or white window with text - that's Terminal!

### 2.2 Navigate to Your Project Folder

In Terminal, type this command and press Enter:

```bash
cd "/Users/maruffarhan/Desktop/untitled folder"
```

**What this does:** Changes directory to your project folder.

**You should see:** The prompt changes to show you're in the right folder.

### 2.3 Run the Upload Script

Type this command and press Enter:

```bash
./push_after_repo_created.sh
```

**What this does:** Runs the script that uploads your code to GitHub.

**What you'll see:**
- Script connecting to GitHub
- Uploading files (this takes 10-30 seconds)
- Success message with repository link

### 2.4 Done! ✅

You'll see:
```
✅ SUCCESS! Code pushed to GitHub!
🌐 Repository: https://github.com/marufrigan/hajj-umrah-assistant
```

---

## 🖼️ Visual Guide

### Terminal Window Looks Like This:

```
Last login: ...
Your-Computer:~ yourname$ 
```

After typing commands:
```
Your-Computer:~ yourname$ cd "/Users/maruffarhan/Desktop/untitled folder"
Your-Computer:untitled folder yourname$ ./push_after_repo_created.sh
🚀 Pushing Code to GitHub
=========================
...
✅ SUCCESS!
```

---

## 🔧 Troubleshooting

### Problem: "Permission denied"
**Solution:**
```bash
chmod +x push_after_repo_created.sh
./push_after_repo_created.sh
```

### Problem: "Repository not found"
**Solution:** Make sure you created the repository in Step 1 first!

### Problem: "Authentication failed"
**Solution:** The token in the script might be expired. Let me know and I'll help update it.

### Problem: "Command not found"
**Solution:** Make sure you're in the right folder:
```bash
cd "/Users/maruffarhan/Desktop/untitled folder"
ls -la push_after_repo_created.sh
```
(Should show the file exists)

---

## 📋 Quick Copy-Paste Commands

Copy and paste these commands one by one into Terminal:

```bash
cd "/Users/maruffarhan/Desktop/untitled folder"
```

Press Enter, then:

```bash
./push_after_repo_created.sh
```

Press Enter.

That's it! 🎉

---

## ✅ Checklist

Before running script:
- [ ] Repository created on GitHub
- [ ] Terminal opened
- [ ] Navigated to project folder
- [ ] Ready to run script

After running script:
- [ ] See "SUCCESS" message
- [ ] Repository link shown
- [ ] Can visit repository on GitHub

---

## 🎯 Summary

1. **Create repo:** https://github.com/new (name: `hajj-umrah-assistant`)
2. **Open Terminal:** Press `Cmd + Space`, type "Terminal"
3. **Navigate:** Type `cd "/Users/maruffarhan/Desktop/untitled folder"`
4. **Run script:** Type `./push_after_repo_created.sh`
5. **Done!** ✅

---

**Need help?** Just ask! 😊

