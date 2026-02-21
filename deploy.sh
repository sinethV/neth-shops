#!/bin/bash
# Deployment preparation script for neth.com

echo "🚀 Preparing neth.com for deployment..."

# Generate a secure secret key
SECRET_KEY=$(python -c "import secrets; print(secrets.token_urlsafe(50))")
echo "Generated SECRET_KEY: $SECRET_KEY"

# Create .env file
cat > .env << EOF
SECRET_KEY=$SECRET_KEY
DEBUG=False
ALLOWED_HOSTS=neth.com,www.neth.com
DATABASE_URL=sqlite:///db.sqlite3
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DOMAIN=neth.com
EOF

echo "✅ Created .env file"

# Collect static files
echo "📦 Collecting static files..."
python manage.py collectstatic --noinput

# Run migrations
echo "🗄️ Running migrations..."
python manage.py migrate

# Create superuser
echo "👤 Creating superuser..."
echo "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin', 'admin@neth.com', 'admin123')" | python manage.py shell

echo "🎉 Deployment preparation complete!"
echo ""
echo "Next steps:"
echo "1. Commit and push to GitHub"
echo "2. Deploy to Railway/Heroku/Render"
echo "3. Register neth.com domain"
echo "4. Configure DNS"
echo "5. Test your live site!"
echo ""
echo "Admin login: admin / admin123"