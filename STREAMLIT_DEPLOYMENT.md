# 🚀 HoloCrypt Streamlit Deployment Guide

This guide will help you deploy your HoloCrypt application to Streamlit Community Cloud.

## 📋 Prerequisites

1. **GitHub Account** - Your code needs to be in a GitHub repository
2. **Streamlit Account** - Sign up at [streamlit.io](https://streamlit.io/)
3. **API Keys** - Have your Resend and Twilio credentials ready

---

## 🎯 Step 1: Prepare Your Repository

### 1.1 Create a GitHub Repository

```bash
cd /Users/punithns/Desktop/HoloCrypt

# Initialize git if not already done
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - HoloCrypt ready for deployment"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/holocrypt.git
git branch -M main
git push -u origin main
```

### 1.2 Verify Required Files

Make sure these files are in your repository:
- ✅ `streamlit_app.py` - Main application
- ✅ `holocrypt_enhanced.py` - Core encryption logic
- ✅ `requirements.txt` - Python dependencies
- ✅ `.streamlit/config.toml` - Streamlit configuration
- ✅ `.streamlit/secrets.toml` - Local secrets (DO NOT commit this!)

---

## 🔐 Step 2: Configure Secrets

### 2.1 Update Local Secrets

Edit `.streamlit/secrets.toml` with your actual credentials:

```toml
# Resend API
RESEND_API_KEY = "re_your_actual_key"

# Twilio SMS
TWILIO_ACCOUNT_SID = "AC..."
TWILIO_AUTH_TOKEN = "your_token"
TWILIO_PHONE_NUMBER = "+1234567890"

# Optional: Pinata IPFS
PINATA_JWT = "your_jwt_token"

# Optional: Supabase
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your_key"

# Deployment URL (update after deployment)
DEPLOYMENT_URL = "https://your-app.streamlit.app"
```

### 2.2 Ensure secrets.toml is in .gitignore

The `.gitignore` file should contain:
```
.streamlit/secrets.toml
.env
```

---

## 🌐 Step 3: Deploy to Streamlit Cloud

### 3.1 Sign In to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io/)
2. Sign in with your GitHub account

### 3.2 Create New App

1. Click **"New app"**
2. Select your repository: `YOUR_USERNAME/holocrypt`
3. Branch: `main`
4. Main file path: `streamlit_app.py`
5. Click **"Deploy!"**

### 3.3 Configure Secrets in Streamlit Cloud

1. In your app dashboard, click **"⚙️ Settings"**
2. Navigate to **"Secrets"**
3. Paste your secrets in TOML format:

```toml
RESEND_API_KEY = "re_your_actual_key"
TWILIO_ACCOUNT_SID = "AC..."
TWILIO_AUTH_TOKEN = "your_token"
TWILIO_PHONE_NUMBER = "+1234567890"
PINATA_JWT = "your_jwt_token"
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your_key"
DEPLOYMENT_URL = "https://your-app.streamlit.app"
```

4. Click **"Save"**

---

## 🔄 Step 4: Update Deployment URL

After your app is deployed, you'll get a URL like:
`https://your-app.streamlit.app`

### 4.1 Update the Secret

1. Go back to **Settings → Secrets**
2. Update `DEPLOYMENT_URL` with your actual URL
3. Save and reboot the app

### 4.2 Update holocrypt_enhanced.py (if needed)

The code already handles this automatically:
```python
deployment_url = os.getenv('DEPLOYMENT_URL', website_url)
```

---

## ✅ Step 5: Test Your Deployment

### 5.1 Test Encryption Flow

1. Open your deployed app
2. Navigate to **"🔒 Encrypt & Send"**
3. Enter a test message
4. Use email: `punithns26@gmail.com` (test mode)
5. Select a cipher and send

### 5.2 Test Decryption Flow

1. Check your email for the PDF
2. Open PDF with the password
3. Scan QR code or copy encrypted text
4. Use **"🔓 Decrypt Message"** tab
5. Enter correct cipher to decrypt

---

## 📱 Step 6: Configure Services

### 6.1 Resend Email Setup

**Test Mode (Current):**
- Can only send to verified email: `punithns26@gmail.com`

**Production Mode:**
1. Go to [resend.com/domains](https://resend.com/domains)
2. Add and verify your domain
3. Update sender email in code:
   ```python
   "from": "noreply@yourdomain.com"
   ```

### 6.2 Twilio SMS Setup

**Trial Account:**
- Can only send to verified phone numbers
- Verify at: [console.twilio.com/us1/develop/phone-numbers/manage/verified](https://console.twilio.com/us1/develop/phone-numbers/manage/verified)

**Production:**
- Upgrade account at [console.twilio.com/billing](https://console.twilio.com/billing)
- Can then send to any phone number

---

## 🛠️ Troubleshooting

### App Won't Start

**Check logs:**
1. In Streamlit Cloud dashboard
2. Click on your app
3. Click **"Manage app"** → **"Logs"**

**Common issues:**
- Missing dependencies in `requirements.txt`
- Syntax errors in code
- Missing or incorrect secrets

### Email Not Sending

**Check:**
1. `RESEND_API_KEY` is correct in secrets
2. Receiver email is `punithns26@gmail.com` in test mode
3. Verify domain for production use

### SMS Not Working

**Check:**
1. All Twilio credentials are correct
2. Phone number is verified (trial account)
3. Phone format: `+1234567890` (international)

### NLTK Data Error

The app automatically downloads NLTK data on first run. If it fails:

Add to `streamlit_app.py` at the top:
```python
import nltk
nltk.download('words', quiet=True)
```

---

## 🔄 Updating Your App

### Push Updates to GitHub

```bash
# Make your changes locally
git add .
git commit -m "Your update message"
git push
```

Streamlit Cloud will automatically rebuild and redeploy your app!

---

## 📊 Monitoring

### View App Metrics

In Streamlit Cloud:
1. Click your app
2. View **"Analytics"** tab
3. Monitor usage, errors, and performance

### Resource Limits

**Free Tier:**
- 1 GB RAM
- 1 CPU core
- Unlimited apps
- Public apps only

For private apps or more resources, upgrade to a paid plan.

---

## 🎨 Customization

### Change Theme

Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor="#667eea"     # Change to your brand color
backgroundColor="#FFFFFF"
secondaryBackgroundColor="#f0f2f6"
textColor="#262730"
```

### Update App Title

In `streamlit_app.py`:
```python
st.set_page_config(
    page_title="Your App Name",
    page_icon="🔐",
)
```

---

## 🔒 Security Best Practices

1. ✅ Never commit `.streamlit/secrets.toml` to GitHub
2. ✅ Use Streamlit Cloud secrets for all API keys
3. ✅ Rotate API keys periodically
4. ✅ Enable 2FA on all service accounts
5. ✅ Use strong passwords for PDF protection
6. ✅ Monitor your API usage regularly

---

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Streamlit Community Forum](https://discuss.streamlit.io/)
- [Resend API Docs](https://resend.com/docs)
- [Twilio Docs](https://www.twilio.com/docs)
- [HoloCrypt GitHub](https://github.com/YOUR_USERNAME/holocrypt)

---

## 🆘 Need Help?

- **Streamlit Issues**: [discuss.streamlit.io](https://discuss.streamlit.io/)
- **Email Issues**: [resend.com/support](https://resend.com/support)
- **SMS Issues**: [support.twilio.com](https://support.twilio.com)

---

## ✨ Success!

Your HoloCrypt app should now be live at:
**https://your-app.streamlit.app**

Share the link with users and enjoy secure encrypted messaging! 🔐

---

*Last updated: November 2025*
