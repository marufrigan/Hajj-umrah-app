# 📤 GitHub Upload Guide

## ✅ Step 1: Create GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right → **"New repository"**
3. Fill in:
   - **Repository name:** `hajj-umrah-assistant` (or your preferred name)
   - **Description:** `Multilingual Hajj/Umrah Assistant App with Live Package Search, Animation Guide, and Image Translation`
   - **Visibility:** Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
4. Click **"Create repository"**

## ✅ Step 2: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
cd "/Users/maruffarhan/Desktop/untitled folder"

# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/hajj-umrah-assistant.git

# Or if you prefer SSH:
# git remote add origin git@github.com:YOUR_USERNAME/hajj-umrah-assistant.git

# Verify remote was added
git remote -v
```

## ✅ Step 3: Push to GitHub

```bash
# Push to GitHub (first time)
git branch -M main
git push -u origin main
```

If you get authentication errors, you may need to:
- Use a Personal Access Token instead of password
- Or set up SSH keys

## ✅ Step 4: Verify Upload

1. Go to your repository on GitHub
2. Check that all files are there
3. Verify README.md displays correctly

## 🔐 Authentication Options

### Option A: Personal Access Token (Recommended)

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a name and select scopes: `repo` (full control)
4. Copy the token
5. When pushing, use the token as your password

### Option B: SSH Keys

```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to SSH agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH and GPG keys → New SSH key
```

## 📝 Quick Commands Reference

```bash
# Check status
git status

# Add all changes
git add .

# Commit changes
git commit -m "Your commit message"

# Push to GitHub
git push origin main

# Pull latest changes
git pull origin main
```

## 🎯 What's Already Done

✅ Git repository initialized
✅ Initial commit created
✅ .gitignore configured (excludes venv, __pycache__, etc.)
✅ README.md updated with all features
✅ All project files staged

## 🚀 Next Steps After Upload

1. **Add Topics/Tags** on GitHub:
   - `hajj`
   - `umrah`
   - `fastapi`
   - `flutter`
   - `multilingual`
   - `islamic-app`

2. **Add a License** (if needed):
   - Go to repository → Settings → General → Scroll to "License"
   - Or add a LICENSE file

3. **Enable GitHub Pages** (optional):
   - For hosting the chatbot HTML files
   - Settings → Pages → Source: main branch

4. **Add Collaborators** (if needed):
   - Settings → Collaborators → Add people

## ⚠️ Important Notes

- **Never commit sensitive data:**
  - API keys
  - Database passwords
  - Firebase credentials
  - `.env` files (already in .gitignore)

- **Large files:**
  - The `venv/` folder is excluded (already in .gitignore)
  - If you have large files, consider Git LFS

- **Private vs Public:**
  - If repository is public, anyone can see the code
  - Make sure no sensitive information is committed

## 🎉 You're Done!

Your project is now on GitHub! Share the repository link with others.

