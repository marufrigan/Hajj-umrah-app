# 🚀 Quick Upload to GitHub

Your GitHub username: **marufrigan**

## Option 1: Use the Helper Script (Easiest)

```bash
cd "/Users/maruffarhan/Desktop/untitled folder"
./upload_to_github.sh
```

The script will:
1. Ask for your repository name
2. Add the remote
3. Push to GitHub

## Option 2: Manual Steps

### Step 1: Create Repository on GitHub

1. Go to: https://github.com/new
2. **Repository name:** `hajj-umrah-assistant` (or your choice)
3. **Description:** `Multilingual Hajj/Umrah Assistant App with Live Package Search, Animation Guide, and Image Translation`
4. **Visibility:** Public or Private
5. **⚠️ IMPORTANT:** Do NOT check "Add a README file" (we already have one)
6. Click **"Create repository"**

### Step 2: Connect and Push

```bash
cd "/Users/maruffarhan/Desktop/untitled folder"

# Add remote (replace REPO_NAME with your actual repository name)
git remote add origin https://github.com/marufrigan/REPO_NAME.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 3: Authentication

If prompted for credentials:
- **Username:** `marufrigan`
- **Password:** Use a **Personal Access Token** (not your GitHub password)

**To create a token:**
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name it: "Hajj Umrah Assistant"
4. Select scope: `repo` (full control)
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)
7. Use this token as your password when pushing

## ✅ Verify Upload

After pushing, visit:
```
https://github.com/marufrigan/YOUR_REPO_NAME
```

You should see all your files there!

## 🎯 Suggested Repository Name

- `hajj-umrah-assistant`
- `multilingual-hajj-app`
- `umrah-package-search-app`
- `hajj-umrah-helper`

## 📝 What's Already Committed

✅ All backend code (FastAPI)
✅ Flutter mobile app
✅ Admin portal
✅ Test chatbot HTML
✅ Umrah animation HTML
✅ All documentation
✅ Database scripts
✅ 117 files total

## ⚠️ Troubleshooting

### "Repository not found"
- Make sure you created the repository on GitHub first
- Check the repository name matches exactly

### "Authentication failed"
- Use Personal Access Token instead of password
- Make sure token has `repo` scope

### "Permission denied"
- Check you're using the correct username: `marufrigan`
- Verify repository name is correct

### "Remote already exists"
```bash
git remote remove origin
# Then add it again
```

---

**Ready to upload?** Run `./upload_to_github.sh` or follow the manual steps above!

