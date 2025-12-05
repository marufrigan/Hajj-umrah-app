#!/bin/bash

# Complete Automatic Upload - Uses GitHub API with token
# This script will create the repo and push everything automatically

set -e

REPO_NAME="hajj-umrah-assistant"
GITHUB_USER="marufrigan"
DESCRIPTION="Multilingual Hajj/Umrah Assistant App with Live Package Search, Animation Guide, and Image Translation"

echo "🚀 Complete Automatic GitHub Upload"
echo "===================================="
echo ""

# Check if we have a GitHub token
if [ -z "$GITHUB_TOKEN" ]; then
    echo "📝 To upload automatically, we need a GitHub Personal Access Token"
    echo ""
    echo "🔑 How to get a token:"
    echo "  1. Go to: https://github.com/settings/tokens"
    echo "  2. Click 'Generate new token (classic)'"
    echo "  3. Name it: 'Hajj Umrah Assistant'"
    echo "  4. Select scope: 'repo' (full control)"
    echo "  5. Click 'Generate token'"
    echo "  6. Copy the token"
    echo ""
    read -sp "Paste your GitHub token here (or press Enter to skip): " GITHUB_TOKEN
    echo ""
    
    if [ -z "$GITHUB_TOKEN" ]; then
        echo "⚠️  No token provided. Using manual method instead..."
        echo ""
        echo "📋 Manual Steps:"
        echo "  1. Create repo at: https://github.com/new"
        echo "     Name: $REPO_NAME"
        echo "     Description: $DESCRIPTION"
        echo "     Visibility: Public"
        echo "     DO NOT initialize with README"
        echo ""
        echo "  2. Then run these commands:"
        echo "     git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git"
        echo "     git branch -M main"
        echo "     git push -u origin main"
        exit 0
    fi
fi

echo "✅ Token provided"
echo ""

# Create repository using GitHub API
echo "📦 Creating repository: $REPO_NAME"

RESPONSE=$(curl -s -w "\n%{http_code}" -X POST \
  -H "Authorization: token $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  https://api.github.com/user/repos \
  -d "{
    \"name\": \"$REPO_NAME\",
    \"description\": \"$DESCRIPTION\",
    \"private\": false
  }")

HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$HTTP_CODE" -eq 201 ]; then
    echo "✅ Repository created successfully!"
    echo ""
    
    # Add remote and push
    echo "🔗 Adding remote..."
    git remote remove origin 2>/dev/null || true
    git remote add origin "https://$GITHUB_TOKEN@github.com/$GITHUB_USER/$REPO_NAME.git"
    
    echo "📤 Pushing code..."
    git branch -M main
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ SUCCESS! Everything uploaded to GitHub!"
        echo "🌐 Repository: https://github.com/$GITHUB_USER/$REPO_NAME"
        echo ""
        echo "🔒 Security Note: Remove token from git config:"
        echo "   git remote set-url origin https://github.com/$GITHUB_USER/$REPO_NAME.git"
    else
        echo "❌ Push failed"
        exit 1
    fi
elif [ "$HTTP_CODE" -eq 422 ]; then
    echo "⚠️  Repository already exists!"
    echo ""
    echo "📤 Pushing to existing repository..."
    git remote remove origin 2>/dev/null || true
    git remote add origin "https://$GITHUB_TOKEN@github.com/$GITHUB_USER/$REPO_NAME.git"
    git branch -M main
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ SUCCESS! Code pushed to existing repository!"
        echo "🌐 Repository: https://github.com/$GITHUB_USER/$REPO_NAME"
    else
        echo "❌ Push failed"
        exit 1
    fi
else
    echo "❌ Failed to create repository"
    echo "HTTP Code: $HTTP_CODE"
    echo "Response: $BODY"
    echo ""
    echo "💡 Try:"
    echo "  1. Check your token has 'repo' scope"
    echo "  2. Verify token is valid"
    echo "  3. Or use manual method (see above)"
    exit 1
fi

