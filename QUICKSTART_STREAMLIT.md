# 🚀 Quick Start Guide - HoloCrypt on Streamlit

## ✅ Your app is now running locally!

**Local URL:** http://localhost:8502

---

## 📋 What You Can Do Now

### 1. Test the App Locally ✅
- Open http://localhost:8502 in your browser
- Try encrypting a message
- Test decryption with correct/wrong ciphers

### 2. Deploy to Streamlit Cloud 🌐

Follow these steps to deploy online:

#### A. Push to GitHub

```bash
cd /Users/punithns/Desktop/HoloCrypt

# Initialize git (if not done)
git init
git add .
git commit -m "Initial commit - HoloCrypt Streamlit app"

# Create repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/holocrypt.git
git branch -M main
git push -u origin main
```

#### B. Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io/)
2. Sign in with GitHub
3. Click **"New app"**
4. Select:
   - Repository: `YOUR_USERNAME/holocrypt`
   - Branch: `main`
   - Main file: `streamlit_app.py`
5. Click **"Deploy"**

#### C. Add Secrets

After deployment, add your API keys:

1. Go to app dashboard → **Settings** → **Secrets**
2. Add your secrets:

```toml
RESEND_API_KEY = "re_your_key"
TWILIO_ACCOUNT_SID = "AC..."
TWILIO_AUTH_TOKEN = "your_token"
TWILIO_PHONE_NUMBER = "+1234567890"
DEPLOYMENT_URL = "https://your-app.streamlit.app"
```

3. **Save** and reboot the app

---

## 🎯 Testing Guide

### Test Email (Current Test Mode)
- **Receiver Email:** `punithns26@gmail.com`
- **Why?** Resend API is in test mode (unverified domain)
- **To fix:** Verify domain at [resend.com/domains](https://resend.com/domains)

### Test SMS
- **Phone Number:** Must be verified in Twilio (trial account)
- **Format:** `+1234567890` (international format)
- **Verify at:** [console.twilio.com](https://console.twilio.com/us1/develop/phone-numbers/manage/verified)

---

## 📁 Important Files

- ✅ `streamlit_app.py` - Main Streamlit application
- ✅ `holocrypt_enhanced.py` - Core encryption logic
- ✅ `requirements.txt` - Python dependencies
- ✅ `.streamlit/config.toml` - Streamlit configuration
- ✅ `.streamlit/secrets.toml` - Local secrets (DO NOT COMMIT!)
- ✅ `STREAMLIT_DEPLOYMENT.md` - Full deployment guide
- ✅ `run_local.sh` - Local run script

---

## 🔄 Running Locally

### Option 1: Use the script
```bash
./run_local.sh
```

### Option 2: Direct command
```bash
python3 -m streamlit run streamlit_app.py --server.port 8502
```

---

## 🛠️ Troubleshooting

### "Module not found" errors
```bash
python3 -m pip install -r requirements.txt
```

### Port already in use
```bash
# Use a different port
python3 -m streamlit run streamlit_app.py --server.port 8503
```

### Can't send emails
- Check: Using `punithns26@gmail.com` as receiver?
- Solution: Verify domain or use test email

### SMS not working
- Check: Phone number verified in Twilio?
- Solution: Add to verified numbers

---

## 📖 Full Documentation

See `STREAMLIT_DEPLOYMENT.md` for complete deployment instructions.

---

## 🎉 Success!

Your HoloCrypt app is ready! Test locally, then deploy to share with the world.

**Next Steps:**
1. ✅ Test encryption/decryption locally
2. 🌐 Push to GitHub
3. 🚀 Deploy on Streamlit Cloud
4. 🔐 Add your API keys as secrets
5. 📧 Verify domain for production emails

---

*Happy Encrypting! 🔐*
