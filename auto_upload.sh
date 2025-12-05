#!/bin/bash

# Auto Upload Script - Creates repo and pushes code automatically
# Requires: GitHub CLI (gh) or manual token

set -e

echo "🚀 Automatic GitHub Upload"
echo "=========================="
echo ""

REPO_NAME="hajj-umrah-assistant"
GITHUB_USER="marufrigan"
DESCRIPTION="Multilingual Hajj/Umrah Assistant App with Live Package Search, Animation Guide, and Image Translation"

# Check if GitHub CLI is installed
if command -v gh &> /dev/null; then
    echo "✅ GitHub CLI found"
    echo ""
    
    # Check if authenticated
    if gh auth status &>/dev/null; then
        echo "✅ GitHub CLI authenticated"
        echo ""
        echo "📦 Creating repository: $REPO_NAME"
        
        # Create repository
        gh repo create "$REPO_NAME" \
            --public \
            --description "$DESCRIPTION" \
            --source=. \
            --remote=origin \
            --push
        
        if [ $? -eq 0 ]; then
            echo ""
            echo "✅ SUCCESS! Repository created and code pushed!"
            echo "🌐 View at: https://github.com/$GITHUB_USER/$REPO_NAME"
            exit 0
        else
            echo "❌ Failed to create repository via CLI"
            exit 1
        fi
    else
        echo "⚠️  GitHub CLI not authenticated"
        echo ""
        echo "Please authenticate first:"
        echo "  gh auth login"
        echo ""
        echo "Then run this script again."
        exit 1
    fi
else
    echo "❌ GitHub CLI not installed"
    echo ""
    echo "📋 Option 1: Install GitHub CLI (Recommended)"
    echo "  brew install gh"
    echo "  gh auth login"
    echo "  Then run this script again"
    echo ""
    echo "📋 Option 2: Use Manual Method"
    echo "  1. Create repo at: https://github.com/new"
    echo "  2. Name: $REPO_NAME"
    echo "  3. Then run:"
    echo "     git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git"
    echo "     git branch -M main"
    echo "     git push -u origin main"
    echo ""
    exit 1
fi

