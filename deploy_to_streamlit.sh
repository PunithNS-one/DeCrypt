#!/bin/bash

# HoloCrypt - Streamlit Cloud Deployment Script
# This script prepares your app for deployment

echo "🔐 HoloCrypt - Deployment Preparation"
echo "======================================"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if git is initialized
if [ ! -d .git ]; then
    echo -e "${YELLOW}⚠️  Git not initialized${NC}"
    echo "Run: git init"
    exit 1
fi

echo -e "${GREEN}✅ Git repository detected${NC}"

# Check for required files
echo ""
echo "📋 Checking required files..."

files=("streamlit_app.py" "holocrypt_enhanced.py" "requirements.txt" ".streamlit/config.toml")
all_files_exist=true

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo -e "${GREEN}✅${NC} $file"
    else
        echo -e "${RED}❌${NC} $file - MISSING!"
        all_files_exist=false
    fi
done

if [ ! "$all_files_exist" = true ]; then
    echo -e "${RED}Some required files are missing!${NC}"
    exit 1
fi

# Check if .gitignore exists and has necessary entries
echo ""
echo "🔒 Checking .gitignore..."
if [ -f .gitignore ]; then
    if grep -q "secrets.toml" .gitignore && grep -q ".env" .gitignore; then
        echo -e "${GREEN}✅${NC} .gitignore properly configured"
    else
        echo -e "${YELLOW}⚠️  .gitignore missing important entries${NC}"
        echo "Make sure it includes:"
        echo "  - .streamlit/secrets.toml"
        echo "  - .env"
    fi
else
    echo -e "${RED}❌${NC} .gitignore not found!"
fi

# Check git status
echo ""
echo "📊 Git Status:"
git status --short

# Check for uncommitted changes
if [ -n "$(git status --porcelain)" ]; then
    echo ""
    echo -e "${YELLOW}⚠️  You have uncommitted changes${NC}"
    echo ""
    read -p "Do you want to commit all changes? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git add .
        read -p "Enter commit message: " commit_msg
        git commit -m "$commit_msg"
        echo -e "${GREEN}✅ Changes committed${NC}"
    fi
fi

# Check if remote is set
echo ""
echo "🌐 Checking remote repository..."
if git remote -v | grep -q origin; then
    echo -e "${GREEN}✅${NC} Remote origin configured:"
    git remote -v | head -n 1
else
    echo -e "${YELLOW}⚠️  No remote repository configured${NC}"
    echo ""
    echo "To add a remote:"
    echo "  git remote add origin https://github.com/YOUR_USERNAME/holocrypt.git"
    echo ""
    read -p "Do you want to add a remote now? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "Enter GitHub repository URL: " repo_url
        git remote add origin "$repo_url"
        echo -e "${GREEN}✅ Remote added${NC}"
    fi
fi

# Check current branch
current_branch=$(git branch --show-current)
echo ""
echo "📍 Current branch: $current_branch"

if [ "$current_branch" != "main" ]; then
    echo -e "${YELLOW}⚠️  You're not on 'main' branch${NC}"
    read -p "Switch to main? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git checkout -b main 2>/dev/null || git checkout main
    fi
fi

# Summary
echo ""
echo "======================================"
echo "📦 Deployment Checklist"
echo "======================================"
echo ""
echo "Before deploying to Streamlit Cloud:"
echo ""
echo "1. ✅ Push to GitHub:"
echo "   git push -u origin main"
echo ""
echo "2. 🌐 Deploy on Streamlit Cloud:"
echo "   → Visit: https://share.streamlit.io/"
echo "   → Sign in with GitHub"
echo "   → Click 'New app'"
echo "   → Select your repository"
echo "   → Main file: streamlit_app.py"
echo "   → Click Deploy"
echo ""
echo "3. 🔐 Add Secrets in Streamlit Cloud:"
echo "   → App Dashboard → Settings → Secrets"
echo "   → Copy from .streamlit/secrets.toml"
echo "   → Update DEPLOYMENT_URL after deployment"
echo ""
echo "4. 📧 Configure Email (Production):"
echo "   → Verify domain: https://resend.com/domains"
echo "   → Update sender email in code"
echo ""
echo "5. 📱 Configure SMS (Optional):"
echo "   → Verify phones: https://console.twilio.com/verified"
echo "   → Or upgrade account for unlimited SMS"
echo ""
echo "======================================"
echo ""
echo -e "${GREEN}🚀 Ready to deploy!${NC}"
echo ""
read -p "Push to GitHub now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    git push -u origin main
    echo ""
    echo -e "${GREEN}✅ Pushed to GitHub!${NC}"
    echo ""
    echo "Next: Deploy on Streamlit Cloud"
    echo "→ https://share.streamlit.io/"
fi

echo ""
echo "Done! 🎉"
