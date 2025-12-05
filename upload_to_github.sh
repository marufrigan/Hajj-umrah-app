#!/bin/bash

# GitHub Upload Script for marufrigan
# Run this after creating the repository on GitHub

echo "🚀 GitHub Upload Script"
echo "========================"
echo ""

# Get repository name from user
read -p "Enter your GitHub repository name (e.g., hajj-umrah-assistant): " REPO_NAME

if [ -z "$REPO_NAME" ]; then
    echo "❌ Repository name cannot be empty!"
    exit 1
fi

GITHUB_USER="marufrigan"
REPO_URL="https://github.com/${GITHUB_USER}/${REPO_NAME}.git"

echo ""
echo "📋 Repository Details:"
echo "  Username: $GITHUB_USER"
echo "  Repository: $REPO_NAME"
echo "  URL: $REPO_URL"
echo ""

# Check if remote already exists
if git remote get-url origin &>/dev/null; then
    echo "⚠️  Remote 'origin' already exists!"
    read -p "Do you want to update it? (y/n): " UPDATE_REMOTE
    if [ "$UPDATE_REMOTE" = "y" ]; then
        git remote set-url origin "$REPO_URL"
        echo "✅ Remote updated"
    else
        echo "❌ Aborted. Please remove existing remote first: git remote remove origin"
        exit 1
    fi
else
    git remote add origin "$REPO_URL"
    echo "✅ Remote added"
fi

# Rename branch to main
git branch -M main
echo "✅ Branch renamed to 'main'"

echo ""
echo "📤 Pushing to GitHub..."
echo ""

# Push to GitHub
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Success! Your project is now on GitHub!"
    echo "🌐 View it at: https://github.com/${GITHUB_USER}/${REPO_NAME}"
else
    echo ""
    echo "❌ Push failed. Common issues:"
    echo "  1. Repository doesn't exist - create it first at https://github.com/new"
    echo "  2. Authentication failed - use Personal Access Token"
    echo "  3. Network issue - check your internet connection"
    echo ""
    echo "💡 To use Personal Access Token:"
    echo "  - Go to: https://github.com/settings/tokens"
    echo "  - Generate new token (classic) with 'repo' scope"
    echo "  - Use token as password when prompted"
fi

