# 🔐 HoloCrypt - Streamlit App

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

Multi-layer encryption system with email delivery, SMS notifications, and beautiful web interface.

## 🚀 Quick Start

### Local Deployment (Testing)

```bash
# 1. Install dependencies
python3 -m pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env with your API keys

# 3. Run the app
./run_local.sh
# OR
python3 -m streamlit run streamlit_app.py --server.port 8502
```

**App will be available at:** http://localhost:8502

### Online Deployment (Production)

```bash
# Use the automated deployment script
./deploy_to_streamlit.sh
```

Or manually:

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/holocrypt.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io/)
   - Sign in with GitHub
   - Click "New app"
   - Select repository: `holocrypt`
   - Main file: `streamlit_app.py`
   - Click "Deploy"

3. **Configure Secrets**
   - App Dashboard → Settings → Secrets
   - Add your API keys (see below)

## 🔑 Required API Keys

Add these to `.streamlit/secrets.toml` (local) or Streamlit Cloud Secrets (production):

```toml
# Required
RESEND_API_KEY = "re_your_key"

# Optional (for SMS)
TWILIO_ACCOUNT_SID = "AC..."
TWILIO_AUTH_TOKEN = "your_token"
TWILIO_PHONE_NUMBER = "+1234567890"

# Optional (for IPFS)
PINATA_JWT = "your_jwt"

# Optional (for database)
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your_key"

# Update after deployment
DEPLOYMENT_URL = "https://your-app.streamlit.app"
```

## 📧 Email Configuration

### Test Mode (Current)
- **Can send to:** `punithns26@gmail.com` only
- **Reason:** Resend API requires domain verification

### Production Mode
1. Verify domain at [resend.com/domains](https://resend.com/domains)
2. Add DNS records
3. Update sender email in code
4. Send to ANY email! ✅

## 📱 SMS Configuration (Optional)

### Trial Account
- **Can send to:** Verified numbers only
- **Verify at:** [console.twilio.com/verified](https://console.twilio.com/us1/develop/phone-numbers/manage/verified)

### Production
- Upgrade account to send to any number
- Cost: ~$0.0079 per SMS

## ✨ Features

- 🔐 **Multi-Layer Encryption** - AES-256 + Custom Ciphers
- 🔤 **5 Cipher Types**
  - Caesar (shift-based)
  - Vigenere (keyword-based)
  - Atbash (alphabet reversal)
  - Rail Fence (zigzag pattern)
  - Substitution (custom mapping)
- 📧 **Email Integration** - Resend API
- 📱 **SMS Notifications** - Twilio integration
- 🔒 **Password-Protected PDFs** - AES-256 encryption
- 📱 **QR Code Generation** - Easy sharing
- 🧩 **NLTK Puzzles** - Wrong cipher shows puzzled text
- 🎨 **Beautiful UI** - Clean Streamlit interface

## 🛠️ Technology Stack

- **Frontend:** Streamlit
- **Backend:** Python 3.8+
- **Encryption:** Cryptography (AES-256)
- **Email:** Resend API
- **SMS:** Twilio API
- **PDF:** ReportLab, PyPDF
- **QR Codes:** qrcode library
- **Puzzles:** NLTK

## 📁 Project Structure

```
holocrypt/
├── streamlit_app.py          # Main Streamlit application
├── holocrypt_enhanced.py     # Core encryption logic
├── requirements.txt          # Python dependencies
├── .streamlit/
│   ├── config.toml          # Streamlit configuration
│   └── secrets.toml         # API keys (local only)
├── .env                     # Environment variables
├── .gitignore              # Git ignore rules
├── run_local.sh            # Local run script
├── deploy_to_streamlit.sh  # Deployment script
└── README.md               # This file
```

## 🧪 Testing

### Test Encryption
1. Navigate to "🔒 Encrypt & Send"
2. Enter a message
3. Select cipher type and parameters
4. Use `punithns26@gmail.com` for testing
5. Click "Encrypt & Send"

### Test Decryption
1. Check email for PDF attachment
2. Open with password
3. Scan QR or copy encrypted text
4. Navigate to "🔓 Decrypt Message"
5. Enter cipher details
6. ✅ Correct cipher = Decrypted message
7. ❌ Wrong cipher = Puzzled output

## 📊 Cipher Examples

### Caesar Cipher
```
Original: HELLO
Shift: 5
Encrypted: MJQQT
```

### Vigenere Cipher
```
Original: HELLO
Keyword: SECRET
Encrypted: ZINCS
```

### Atbash Cipher
```
Original: HELLO
Encrypted: SVOOL
```

### Rail Fence Cipher
```
Original: HELLO
Rails: 3
Encrypted: HOELL
```

## 🐛 Troubleshooting

### Module Not Found
```bash
python3 -m pip install -r requirements.txt
```

### Port Already in Use
```bash
python3 -m streamlit run streamlit_app.py --server.port 8503
```

### Email Not Sending
- Using test email `punithns26@gmail.com`?
- Check RESEND_API_KEY is correct
- Verify domain for production

### SMS Not Working
- Phone number verified in Twilio?
- Using international format (+1...)?
- Check Twilio credentials

### App Won't Start on Streamlit Cloud
- Check logs in Streamlit dashboard
- Verify all secrets are set
- Confirm requirements.txt is complete

## 📖 Documentation

- [Streamlit Deployment Guide](STREAMLIT_DEPLOYMENT.md) - Complete deployment instructions
- [Quick Start Guide](QUICKSTART_STREAMLIT.md) - Quick reference
- [Deployment Summary](DEPLOYMENT_SUMMARY.md) - Setup summary

## 🔒 Security

- ✅ AES-256 encryption
- ✅ Password-protected PDFs
- ✅ SMS password delivery
- ✅ No plaintext in emails
- ✅ Environment-based secrets
- ✅ Wrong cipher protection

## 📝 License

MIT License - Feel free to use and modify!

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

- **Streamlit:** [docs.streamlit.io](https://docs.streamlit.io/)
- **Resend:** [resend.com/docs](https://resend.com/docs)
- **Twilio:** [twilio.com/docs](https://twilio.com/docs)

## ✨ Status

🟢 **DEPLOYED & RUNNING**

- ✅ Local deployment: http://localhost:8502
- ✅ All dependencies installed
- ✅ Email service configured
- ✅ SMS service configured
- ✅ Ready for Streamlit Cloud deployment

## 🎉 Next Steps

1. Test locally at http://localhost:8502
2. Run `./deploy_to_streamlit.sh` to deploy
3. Add secrets in Streamlit Cloud
4. Share your app URL!

---

**Built with ❤️ using Streamlit, Python, and state-of-the-art encryption**

*Last updated: November 22, 2025*
