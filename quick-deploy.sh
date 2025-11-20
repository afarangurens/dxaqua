#!/bin/bash

# DxAqua Quick Deploy Script
# This script helps you push your landing page to GitHub

echo "======================================"
echo "DxAqua Landing Page - Git Deploy"
echo "======================================"
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "Initializing Git repository..."
    git init
    echo "✓ Git initialized"
    echo ""
fi

# Check if user is configured
if [ -z "$(git config user.name)" ]; then
    echo "Git user not configured. Let's set it up:"
    read -p "Enter your name: " username
    read -p "Enter your email: " useremail
    git config user.name "$username"
    git config user.email "$useremail"
    echo "✓ Git user configured"
    echo ""
fi

# Check if remote exists
if ! git remote | grep -q origin; then
    echo "No remote repository configured."
    echo ""
    echo "Please create a repository on GitHub first, then enter the URL:"
    echo "Example: https://github.com/YOUR-USERNAME/dxaqua-landing-page.git"
    read -p "Enter GitHub repository URL: " repo_url
    git remote add origin "$repo_url"
    echo "✓ Remote added"
    echo ""
fi

# Show status
echo "Current status:"
git status --short
echo ""

# Add all files
echo "Adding all files..."
git add .
echo "✓ Files added"
echo ""

# Commit
read -p "Enter commit message (or press Enter for default): " commit_msg
if [ -z "$commit_msg" ]; then
    commit_msg="Update DxAqua landing page"
fi

git commit -m "$commit_msg"
echo "✓ Changes committed"
echo ""

# Check if main branch exists
if ! git branch | grep -q main; then
    echo "Creating main branch..."
    git branch -M main
fi

# Push
echo "Pushing to GitHub..."
if git push -u origin main; then
    echo ""
    echo "======================================"
    echo "✓ Successfully pushed to GitHub!"
    echo "======================================"
    echo ""
    echo "Next steps:"
    echo "1. Go to your repository on GitHub"
    echo "2. Click Settings → Pages"
    echo "3. Select 'Deploy from branch' → main branch"
    echo "4. Your site will be live at:"
    echo "   https://YOUR-USERNAME.github.io/REPO-NAME/"
else
    echo ""
    echo "======================================"
    echo "⚠ Push failed"
    echo "======================================"
    echo ""
    echo "Common fixes:"
    echo "1. Make sure you created the repository on GitHub"
    echo "2. Check your repository URL is correct"
    echo "3. Ensure you have push permissions"
    echo "4. You may need to authenticate (use a Personal Access Token)"
    echo ""
    echo "For help, see GIT-DEPLOYMENT-GUIDE.md"
fi
