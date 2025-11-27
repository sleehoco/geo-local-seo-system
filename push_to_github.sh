#!/bin/bash
# Bash script to push to GitHub
# Run this after creating the repository on GitHub

GITHUB_USERNAME=$1
REPO_NAME=${2:-"geo-local-seo-system"}

if [ -z "$GITHUB_USERNAME" ]; then
    echo "❌ Usage: ./push_to_github.sh YOUR_USERNAME [REPO_NAME]"
    echo "   Example: ./push_to_github.sh johndoe geo-local-seo-system"
    exit 1
fi

echo "🚀 Setting up GitHub remote..."

# Check if remote already exists
if git remote get-url origin &>/dev/null; then
    echo "⚠️  Remote 'origin' already exists. Removing..."
    git remote remove origin
fi

# Add remote
REMOTE_URL="https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
echo "📦 Adding remote: $REMOTE_URL"
git remote add origin "$REMOTE_URL"

# Check current branch
CURRENT_BRANCH=$(git branch --show-current)
if [ "$CURRENT_BRANCH" != "main" ]; then
    echo "🔄 Renaming branch to 'main'..."
    git branch -M main
fi

# Push to GitHub
echo "⬆️  Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo "✅ Successfully pushed to GitHub!"
    echo "🌐 Repository: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
else
    echo "❌ Failed to push. Make sure:"
    echo "   1. Repository exists on GitHub"
    echo "   2. You have push access"
    echo "   3. You're authenticated"
fi

