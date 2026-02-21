# 🚀 Deployment Guide for neth.com

## Step 1: Choose a Hosting Platform

### Recommended Options:

#### 🌟 **Railway** (Easiest - Free tier available)
- **Pros**: Git-based deployment, PostgreSQL included, easy scaling
- **Free tier**: 512MB RAM, 1GB storage
- **URL**: https://railway.app

#### 🚀 **Heroku** (Popular choice)
- **Pros**: Mature platform, many add-ons
- **Free tier**: Limited, but good for testing
- **URL**: https://heroku.com

#### 🐙 **Render** (Good alternative)
- **Pros**: Free tier, PostgreSQL included
- **Free tier**: 750 hours/month
- **URL**: https://render.com

## Step 2: Domain Registration

### Register neth.com:
1. Go to a domain registrar:
   - **Namecheap**: https://namecheap.com
   - **GoDaddy**: https://godaddy.com
   - **Google Domains**: https://domains.google

2. Search for "neth.com" and purchase it
3. **Cost**: ~$10-15/year

## Step 3: Deploy Your Application

### For Railway (Recommended):

1. **Create Railway Account**
   - Sign up at https://railway.app
   - Connect your GitHub account

2. **Deploy Project**
   ```bash
   # Create new project on Railway
   # Connect your GitHub repository
   # Railway will auto-detect Python/Django
   ```

3. **Environment Variables** (in Railway dashboard):
   ```
   SECRET_KEY=your-super-secret-key-here
   DEBUG=False
   ALLOWED_HOSTS=neth.com,www.neth.com
   DATABASE_URL=postgresql://... (auto-provided by Railway)
   EMAIL_HOST=smtp.gmail.com
   EMAIL_PORT=587
   EMAIL_USE_TLS=True
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   ```

4. **Database Migration**
   ```bash
   # In Railway shell or locally:
   python manage.py migrate
   python manage.py collectstatic --noinput
   ```

### For Heroku:

1. **Install Heroku CLI**
2. **Login and create app**:
   ```bash
   heroku login
   heroku create neth-ecommerce
   ```

3. **Set environment variables**:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=neth.com,www.neth.com
   ```

4. **Deploy**:
   ```bash
   git push heroku main
   heroku run python manage.py migrate
   heroku run python manage.py collectstatic --noinput
   ```

## Step 4: Domain Configuration

### Point neth.com to your hosting:

1. **Get your hosting IP/domain** from Railway/Heroku dashboard

2. **Update DNS records** at your domain registrar:
   ```
   Type: CNAME
   Name: www
   Value: your-railway-app.railway.app (or Heroku domain)

   Type: A
   Name: @
   Value: [hosting IP address]
   ```

3. **SSL Certificate**: Most platforms (Railway, Heroku) provide free SSL automatically

## Step 5: Final Setup

1. **Create admin user**:
   ```bash
   # In your hosting shell:
   python manage.py createsuperuser
   ```

2. **Test your domain**: Visit https://neth.com

3. **Custom domain in hosting**:
   - Add `neth.com` and `www.neth.com` to your hosting platform's custom domains

## Step 6: Production Database

For production, consider switching from SQLite to PostgreSQL:

1. Railway/Heroku provide PostgreSQL automatically
2. Update your settings to use `dj_database_url`

## Step 7: Email Configuration

Set up email for order confirmations:

1. Use Gmail, Outlook, or SendGrid
2. Configure environment variables
3. Test email sending

## Step 8: Monitoring & Scaling

1. **Monitor performance** with hosting platform tools
2. **Set up backups** for your database
3. **Scale up** as your traffic grows

## Cost Estimate:
- **Domain**: $12/year
- **Hosting**: $0-10/month (free tiers available)
- **Database**: $0-5/month
- **SSL**: Free (included)
- **Total**: ~$15-25/year initially

## Need Help?
- Railway docs: https://docs.railway.app/
- Django deployment: https://docs.djangoproject.com/en/4.2/howto/deployment/
- Domain setup: Check your registrar's documentation

Your e-commerce site will be live at https://neth.com! 🛒✨