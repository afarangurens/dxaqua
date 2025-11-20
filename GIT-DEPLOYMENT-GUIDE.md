# Git Deployment Guide for DxAqua Landing Page

## Prerequisites
- Git installed on your system
- GitHub account
- Repository created on GitHub (or you'll create one)

## Step-by-Step Guide

### 1. Initialize Git Repository (if not already done)
```bash
cd /home/gottweiss/dxaqua
git init
```

### 2. Configure Git (if first time)
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 3. Create .gitignore File
```bash
# This is already created for you - see .gitignore in the project
# It excludes Windows Zone.Identifier files
```

### 4. Add All Files to Git
```bash
git add .
```

### 5. Create Your First Commit
```bash
git commit -m "Initial commit: DxAqua landing page with carousel"
```

### 6. Create a New Repository on GitHub
1. Go to https://github.com
2. Click the "+" icon (top right) → "New repository"
3. Name it: `dxaqua-landing-page` (or your preferred name)
4. **Don't** initialize with README (you already have one)
5. Click "Create repository"

### 7. Link Your Local Repository to GitHub
```bash
# Replace YOUR-USERNAME with your GitHub username
git remote add origin https://github.com/YOUR-USERNAME/dxaqua-landing-page.git

# Or if using SSH:
git remote add origin git@github.com:YOUR-USERNAME/dxaqua-landing-page.git
```

### 8. Push to GitHub
```bash
# For first push
git branch -M main
git push -u origin main

# For subsequent pushes
git push
```

### 9. Enable GitHub Pages (Free Hosting)
1. Go to your repository on GitHub
2. Click "Settings" tab
3. Scroll to "Pages" section (left sidebar)
4. Under "Source", select "Deploy from a branch"
5. Select branch: `main` and folder: `/ (root)`
6. Click "Save"
7. Wait 2-3 minutes
8. Your site will be live at: `https://YOUR-USERNAME.github.io/dxaqua-landing-page/`

## Future Updates

### Making Changes
```bash
# 1. Make your changes to files

# 2. Check what changed
git status

# 3. Add the changes
git add .

# 4. Commit with a descriptive message
git commit -m "Update: description of what you changed"

# 5. Push to GitHub
git push
```

### Common Commands
```bash
# Check status
git status

# View commit history
git log --oneline

# See what changed
git diff

# Undo changes (before commit)
git checkout -- filename

# View remote repository
git remote -v
```

## Alternative: Deploy to Other Platforms

### Netlify (Recommended for beginners)
1. Go to https://netlify.com
2. Drag and drop your `dxaqua` folder
3. Done! Gets a URL instantly

### Vercel
1. Go to https://vercel.com
2. Import Git repository
3. Deploy automatically

### Custom Domain (Optional)
Once deployed on GitHub Pages, Netlify, or Vercel, you can:
1. Purchase domain (e.g., dxaqua.com)
2. Point it to your deployment
3. Follow platform's custom domain guide

## Troubleshooting

### Push Rejected
```bash
# Pull latest changes first
git pull origin main

# Then push again
git push
```

### Wrong Remote URL
```bash
# Remove existing remote
git remote remove origin

# Add correct one
git remote add origin https://github.com/YOUR-USERNAME/repo-name.git
```

### Large File Warning
Your images are large (9-16MB each). Git will accept them, but consider:
- Using Git LFS for large files
- Or optimizing images to 1-2MB each

### Authentication Issues
GitHub no longer accepts passwords. Use:
- **Personal Access Token** (Settings → Developer Settings → Personal Access Tokens)
- **SSH Keys** (recommended for frequent use)

## Quick Reference

```bash
# Complete workflow for first time
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/repo.git
git branch -M main
git push -u origin main

# Regular update workflow
git add .
git commit -m "Your update message"
git push
```

## Files in Your Repository
- index.html (Main page)
- styles.css (Styling)
- script.js (Functionality)
- README.md (Documentation)
- CAROUSEL-INFO.md (Carousel guide)
- images/ (3 carousel images)
- .gitignore (Excludes unnecessary files)

## Need Help?
- GitHub Docs: https://docs.github.com
- Git Basics: https://git-scm.com/book/en/v2
- GitHub Pages: https://pages.github.com
