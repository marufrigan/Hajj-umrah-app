#!/bin/bash

# Script to push code after repository is created manually
# Run this after you create the repo on GitHub

set -e

REPO_NAME="hajj-umrah-assistant"
GITHUB_USER="marufrigan"
# Token removed for security - use GitHub CLI authentication instead
# Run: gh auth login --web -s repo

echo "🚀 Pushing Code to GitHub"
echo "========================="
echo ""

# Remove existing remote if any
git remote remove origin 2>/dev/null || true

# Add remote with token
echo "🔗 Adding remote..."
git remote add origin "https://$TOKEN@github.com/$GITHUB_USER/$REPO_NAME.git"

# Rename branch to main
echo "📝 Renaming branch to main..."
git branch -M main

# Push to GitHub
echo "📤 Pushing code..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ SUCCESS! Code pushed to GitHub!"
    echo "🌐 Repository: https://github.com/$GITHUB_USER/$REPO_NAME"
    echo ""
    echo "🔒 Removing token from git config for security..."
    git remote set-url origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
    echo "✅ Done!"
    echo ""
    echo "🎉 Your project is now live on GitHub!"
else
    echo ""
    echo "❌ Push failed. Make sure:"
    echo "  1. Repository exists at: https://github.com/$GITHUB_USER/$REPO_NAME"
    echo "  2. Token has 'repo' scope"
    exit 1
fi

