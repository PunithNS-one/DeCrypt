# Vercel Deployment Guide for HoloCrypt

## Prerequisites
- Vercel account (https://vercel.com)
- GitHub repository with HoloCrypt code
- Environment variables ready

## Deployment Steps

### 1. Install Vercel CLI (Optional)
```bash
npm install -g vercel
```

### 2. Deploy via Vercel Dashboard (Recommended)

#### Step 1: Connect Repository
1. Go to https://vercel.com/dashboard
2. Click "Add New" → "Project"
3. Import your GitHub repository: `PunithNS-one/DeCrypt`
4. Select the repository and click "Import"

#### Step 2: Configure Project
- **Framework Preset**: Other
- **Root Directory**: `./`
- **Build Command**: Leave empty (handled by vercel.json)
- **Output Directory**: Leave empty
- **Install Command**: `pip install -r requirements.txt && cd frontenddd && npm install`

#### Step 3: Add Environment Variables
Add the following environment variables in Vercel dashboard:

**Required Variables:**
```
RESEND_API_KEY=your_resend_api_key_here
TWILIO_ACCOUNT_SID=your_twilio_account_sid_here
TWILIO_AUTH_TOKEN=your_twilio_auth_token_here
TWILIO_PHONE_NUMBER=your_twilio_phone_number_here
TWILIO_API_KEY_SID=your_twilio_api_key_sid_here
TWILIO_API_KEY_SECRET=your_twilio_api_key_secret_here
```

> **Note**: Replace placeholder values with your actual credentials from the `.env` file.

**Optional Variables:**
```
DEPLOYMENT_URL=https://your-app.vercel.app
WEBSITE_URL=https://your-app.vercel.app/decrypt
```

#### Step 4: Deploy
1. Click "Deploy"
2. Wait for build to complete
3. Your app will be live at `https://your-app-name.vercel.app`

### 3. Deploy via CLI (Alternative)

```bash
# Login to Vercel
vercel login

# Deploy to production
vercel --prod

# Follow prompts to:
# - Link to existing project or create new
# - Confirm settings
```

## Post-Deployment Steps

### 1. Update Frontend API URL
After deployment, update the API URL in the frontend:
- File: `frontenddd/src/components/Dashboard.jsx`
- Replace `http://localhost:5001` with your Vercel API URL
- Commit and push changes
- Vercel will auto-redeploy

### 2. Update QR Code URLs
Update `DEPLOYMENT_URL` in your environment variables to your Vercel URL.

### 3. Test the Application
1. Visit your Vercel URL
2. Test authentication (Login/Register)
3. Test encryption workflow:
   - Enter message
   - Select cipher
   - Add recipient email
   - Click "Encrypt & Send"
4. Check email delivery
5. Test decryption with received PDF

## Vercel Configuration Explained

### vercel.json
```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    },
    {
      "src": "frontenddd/package.json",
      "use": "@vercel/static-build"
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "app.py"
    },
    {
      "src": "/(.*)",
      "dest": "frontenddd/dist/$1"
    }
  ]
}
```

This configuration:
- Builds Python backend with `@vercel/python`
- Builds React frontend with `@vercel/static-build`
- Routes `/api/*` to Flask backend
- Routes everything else to React frontend

## Troubleshooting

### Issue: Build Fails
- Check build logs in Vercel dashboard
- Ensure all dependencies are in `requirements.txt`
- Verify Python version compatibility

### Issue: API Not Working
- Check environment variables are set correctly
- Verify API routes start with `/api/`
- Check CORS configuration in `app.py`

### Issue: Frontend Not Loading
- Ensure build completed successfully
- Check `frontenddd/dist` folder was created
- Verify Vite build configuration

### Issue: Environment Variables Not Working
- Re-deploy after adding environment variables
- Check variable names match exactly
- Ensure no extra spaces in values

## Continuous Deployment

Vercel automatically deploys when you push to your main branch:
```bash
git add .
git commit -m "Update configuration"
git push origin main
```

Vercel will:
1. Detect the push
2. Build your project
3. Deploy to production
4. Provide deployment URL

## Custom Domain (Optional)

1. Go to Project Settings → Domains
2. Add your custom domain
3. Update DNS records as instructed
4. Wait for SSL certificate provisioning

## Monitoring

- View deployment logs: Vercel Dashboard → Deployments → View Logs
- Monitor function execution: Vercel Dashboard → Analytics
- Check errors: Vercel Dashboard → Logs

## Cost

Vercel Free Tier includes:
- 100GB bandwidth
- Serverless function executions
- Automatic SSL
- Global CDN

For production apps with high traffic, consider upgrading to Pro plan.

## Support

- Vercel Docs: https://vercel.com/docs
- Vercel Support: https://vercel.com/support
- HoloCrypt Issues: https://github.com/PunithNS-one/DeCrypt/issues
