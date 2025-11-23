# Render.com Deployment Guide for HoloCrypt

## Overview
This guide will help you deploy the complete HoloCrypt application (Flask backend + React frontend) to Render.com.

## Prerequisites
- Render.com account (https://render.com - Free tier available)
- GitHub repository with HoloCrypt code
- Environment variables ready

## Deployment Steps

### Option 1: Deploy via Render Dashboard (Recommended)

#### Step 1: Create Render Account
1. Go to https://render.com
2. Sign up with GitHub account
3. Authorize Render to access your repositories

#### Step 2: Deploy Flask Backend API

1. **Click "New +" → "Web Service"**
2. **Connect Repository**: Select `PunithNS-one/DeCrypt`
3. **Configure Service**:
   - **Name**: `holocrypt-api`
   - **Region**: Choose closest to you
   - **Branch**: `main`
   - **Root Directory**: Leave empty
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - **Plan**: Free

4. **Add Environment Variables**:
   ```
   RESEND_API_KEY=your_resend_api_key_here
   TWILIO_ACCOUNT_SID=your_twilio_account_sid_here
   TWILIO_AUTH_TOKEN=your_twilio_auth_token_here
   TWILIO_PHONE_NUMBER=your_twilio_phone_number_here
   TWILIO_API_KEY_SID=your_twilio_api_key_sid_here
   TWILIO_API_KEY_SECRET=your_twilio_api_key_secret_here
   PYTHON_VERSION=3.12.0
   ```
   
   > **Important**: Use your actual credentials from `.env` file

5. **Click "Create Web Service"**
6. **Note the URL** (e.g., `https://holocrypt-api.onrender.com`)

#### Step 3: Deploy React Frontend

1. **Click "New +" → "Static Site"**
2. **Connect Repository**: Select `PunithNS-one/DeCrypt`
3. **Configure Service**:
   - **Name**: `holocrypt-frontend`
   - **Branch**: `main`
   - **Root Directory**: `frontenddd`
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `dist`

4. **Add Environment Variables**:
   ```
   VITE_SUPABASE_URL=https://scbttysllbqfqqthdfjx.supabase.co
   VITE_SUPABASE_ANON_KEY=<your_supabase_anon_key>
   VITE_API_URL=https://holocrypt-api.onrender.com
   ```
   
   > **Important**: Replace `VITE_API_URL` with your actual backend API URL from Step 2

5. **Click "Create Static Site"**

### Option 2: Deploy Using Blueprint (render.yaml)

This project includes a `render.yaml` file for automated deployment.

1. Go to Render Dashboard
2. Click "New +" → "Blueprint"
3. Connect your repository: `PunithNS-one/DeCrypt`
4. Render will auto-detect `render.yaml`
5. Add environment variables as prompted
6. Click "Apply"

## Post-Deployment Steps

### 1. Update Frontend API URL

The frontend needs to know where your backend API is deployed:

1. Go to Render Dashboard → holocrypt-frontend → Environment
2. Add/Update: `VITE_API_URL=https://holocrypt-api.onrender.com`
3. Save and redeploy

Or update in code (`frontenddd/src/components/Dashboard.jsx`):
```javascript
const API_URL = import.meta.env.VITE_API_URL || 'https://holocrypt-api.onrender.com';
```

### 2. Update CORS Settings

Ensure your Flask backend allows requests from the frontend domain:

In `app.py`, update CORS:
```python
CORS(app, resources={
    r"/api/*": {
        "origins": [
            "http://localhost:3000",
            "https://holocrypt-frontend.onrender.com"
        ]
    }
})
```

### 3. Update Environment Variables

Set the deployment URL in backend environment:
```
DEPLOYMENT_URL=https://holocrypt-frontend.onrender.com
WEBSITE_URL=https://holocrypt-frontend.onrender.com/decrypt
```

### 4. Test the Application

1. Visit your frontend URL: `https://holocrypt-frontend.onrender.com`
2. Test registration/login
3. Test encryption workflow:
   - Enter message
   - Select cipher
   - Add recipient email
   - Click "Encrypt & Send"
4. Check email delivery
5. Test decryption

## Important Notes

### Free Tier Limitations
- Backend spins down after 15 minutes of inactivity
- First request after spin-down takes 30-60 seconds
- 750 hours/month free (enough for 1 service running 24/7)
- Can upgrade to paid plan for always-on services

### Cold Start
When the backend spins down, the first API call will be slow. Consider:
- Upgrading to paid plan ($7/month) for always-on
- Adding a health check endpoint that pings every 10 minutes
- Showing a loading message to users on first request

### Build Time
- Backend: ~5-10 minutes (installing Python packages)
- Frontend: ~2-3 minutes (npm install + build)

## Monitoring & Logs

### View Logs
- Render Dashboard → Your Service → Logs tab
- Real-time logs for debugging

### Monitor Performance
- Render Dashboard → Your Service → Metrics tab
- CPU, memory, and request metrics

## Troubleshooting

### Issue: Build Fails
**Check**:
- Build logs in Render dashboard
- Python version compatibility
- All dependencies in requirements.txt

**Fix**:
- Update Python version in environment
- Pin package versions
- Check for missing system dependencies

### Issue: API Not Responding
**Check**:
- Service status (should be "Live")
- Environment variables are set
- Logs for errors

**Fix**:
- Restart service
- Check CORS configuration
- Verify start command

### Issue: Frontend Can't Connect to Backend
**Check**:
- VITE_API_URL is set correctly
- Backend URL is accessible
- CORS allows frontend domain

**Fix**:
- Update VITE_API_URL environment variable
- Add frontend domain to CORS origins
- Redeploy frontend after env var changes

### Issue: Email/SMS Not Working
**Check**:
- Resend and Twilio API keys are set
- Keys are valid (not expired)
- Check backend logs for API errors

**Fix**:
- Verify environment variables
- Test API keys independently
- Check API quotas/limits

## Custom Domain (Optional)

### Add Custom Domain to Frontend
1. Go to Render Dashboard → holocrypt-frontend → Settings
2. Click "Add Custom Domain"
3. Enter your domain (e.g., holocrypt.yourdomain.com)
4. Add CNAME record in your DNS:
   ```
   CNAME holocrypt holocrypt-frontend.onrender.com
   ```
5. Wait for SSL certificate provisioning

### Add Custom Domain to Backend
Same process for the API if you want a custom API domain.

## Continuous Deployment

Render automatically deploys when you push to your GitHub repository:

```bash
# Make changes
git add .
git commit -m "Update feature"
git push origin main

# Render will automatically:
# 1. Detect the push
# 2. Build your application
# 3. Deploy to production
# 4. Run health checks
```

## Cost Optimization

### Free Tier Strategy
- Host backend on Render (750 hours/month free)
- Frontend is free (static sites)
- Use Vercel for frontend as alternative (unlimited free static)

### Upgrade When Needed
- Backend always-on: $7/month
- More resources: $25/month
- Database: $7/month (if needed later)

## Alternative: Separate Deployments

If you want to use different providers:

**Backend Options**:
- ✅ Render.com (Recommended - handles large Python deps)
- Railway.app (similar to Render)
- PythonAnywhere (Python-specific)
- Fly.io (Docker-based)

**Frontend Options**:
- ✅ Vercel (Already deployed: https://hahaha-k0ixw5kqw-punithsuresh679-1405s-projects.vercel.app)
- Netlify
- Cloudflare Pages
- GitHub Pages

## Support Resources

- Render Docs: https://render.com/docs
- Render Community: https://community.render.com
- HoloCrypt Issues: https://github.com/PunithNS-one/DeCrypt/issues

## Next Steps

1. Deploy backend to Render
2. Note the backend URL
3. Update frontend environment with backend URL
4. Deploy/redeploy frontend
5. Test complete workflow
6. Monitor logs for any issues
7. Consider upgrading if you need always-on backend
