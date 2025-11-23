# HoloCrypt Deployment Guide

## 🚀 How to Deploy Your HoloCrypt App

### Option 1: Streamlit Community Cloud (Recommended & Free)

1. **Prepare Your Repository**
   ```bash
   # Make sure all files are committed
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

2. **Create requirements.txt**
   Already created with all dependencies:
   - streamlit
   - cryptography
   - qrcode
   - pillow
   - numpy
   - nltk
   - reportlab
   - requests
   - python-dotenv
   - pypdf

3. **Deploy to Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository: `PunithNS-pixel/DS-Projects`
   - Set main file: `streamlit_app.py`
   - Click "Deploy"

4. **Set Environment Variables**
   In Streamlit Cloud settings, add:
   ```
   RESEND_API_KEY=re_gDc5Qt7T_8XAdPpZx2dRajsS9CHMJhXiP
   DEPLOYMENT_URL=https://your-app-name.streamlit.app
   ```

5. **Update QR Code URLs**
   Once deployed, your app will be at:
   `https://your-app-name.streamlit.app`
   
   Update the `DEPLOYMENT_URL` in environment variables to this URL.

### Option 2: Heroku

1. **Create Procfile**
   ```
   web: streamlit run streamlit_app.py --server.port=$PORT
   ```

2. **Deploy**
   ```bash
   heroku create your-holocrypt-app
   heroku config:set RESEND_API_KEY=re_gDc5Qt7T_8XAdPpZx2dRajsS9CHMJhXiP
   heroku config:set DEPLOYMENT_URL=https://your-holocrypt-app.herokuapp.com
   git push heroku main
   ```

### Option 3: AWS/GCP/Azure

Follow standard Python web app deployment procedures for your chosen platform.

## 📧 Email Configuration for Production

### Current Status: Test Mode
- Can only send to: `punithns26@gmail.com`
- Using Resend's test sender: `onboarding@resend.dev`

### To Send to Any Email:

1. **Verify Your Domain**
   - Go to [resend.com/domains](https://resend.com/domains)
   - Add your domain (e.g., `yourdomain.com`)
   - Add DNS records as instructed
   - Wait for verification

2. **Update Sender Email**
   In `holocrypt_enhanced.py`, change:
   ```python
   "from": "onboarding@resend.dev"  # Change this
   ```
   To:
   ```python
   "from": "noreply@yourdomain.com"  # Your verified domain
   ```

## 📱 SMS Configuration (Optional)

### Current Status: Simulated
The SMS feature is currently simulated and prints to console.

### To Enable Real SMS:

#### Option A: Twilio
1. Sign up at [twilio.com](https://www.twilio.com)
2. Get Account SID and Auth Token
3. Get a Twilio phone number
4. Install: `pip install twilio`
5. Update `send_password_hint_sms()` in `holocrypt_enhanced.py`:
   ```python
   from twilio.rest import Client
   
   account_sid = os.getenv('TWILIO_ACCOUNT_SID')
   auth_token = os.getenv('TWILIO_AUTH_TOKEN')
   twilio_phone = os.getenv('TWILIO_PHONE_NUMBER')
   
   client = Client(account_sid, auth_token)
   message = client.messages.create(
       body=password_hint,
       from_=twilio_phone,
       to=receiver_phone
   )
   ```

#### Option B: AWS SNS
1. Set up AWS account and SNS
2. Install: `pip install boto3`
3. Configure AWS credentials
4. Update function to use SNS

## 🔐 Security Best Practices

1. **Never commit .env file**
   - Already in .gitignore
   - Use environment variables in production

2. **Rotate API Keys**
   - Change keys periodically
   - Use different keys for dev/prod

3. **Rate Limiting**
   - Implement user rate limits
   - Prevent abuse

4. **PDF Password Strength**
   - Encourage strong passwords
   - Consider adding password strength meter

## 🧪 Testing the Deployment

1. **Test QR Code**
   - Generate an encrypted message
   - Scan QR code with phone
   - Verify it redirects to your deployed URL

2. **Test Email**
   - Send test email to your verified email
   - Check PDF attachment
   - Verify password protection works

3. **Test Decryption**
   - Try correct cipher: should decrypt
   - Try wrong cipher: should show puzzle

## 📊 Monitoring

- Check Resend dashboard for email delivery stats
- Monitor Streamlit Cloud logs for errors
- Track user engagement

## 🔄 Updating After Deployment

1. Make changes locally
2. Test thoroughly
3. Commit and push to GitHub
4. Streamlit Cloud auto-deploys on push

## 💡 Pro Tips

1. **Custom Domain**: Connect your own domain in Streamlit Cloud settings
2. **Analytics**: Add Google Analytics for usage tracking
3. **Feedback**: Add a feedback form for users
4. **Documentation**: Keep README.md updated

## 🆘 Troubleshooting

### QR Code Not Working
- Check DEPLOYMENT_URL is set correctly
- Verify URL is accessible publicly
- Test URL in browser first

### Email Not Sending
- Verify RESEND_API_KEY is set
- Check domain verification status
- Review Resend dashboard for errors

### PDF Password Issues
- Ensure pypdf is installed
- Test with simple passwords first
- Check PDF reader compatibility

## 📚 Additional Resources

- [Streamlit Docs](https://docs.streamlit.io)
- [Resend Docs](https://resend.com/docs)
- [Twilio SMS Docs](https://www.twilio.com/docs/sms)

---

**Your app is ready to deploy! 🚀**

For deployment URL, update `.env`:
```bash
DEPLOYMENT_URL=https://your-actual-deployed-url.com
```
