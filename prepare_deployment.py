#!/usr/bin/env python
"""
Railway Deployment Preparation Script
Run this before deploying to Railway
"""
import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and print status"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def main():
    print("🚀 Preparing neth.com for Railway deployment...\n")

    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("❌ Please run this script from the Django project root directory")
        sys.exit(1)

    # Collect static files
    if not run_command("python manage.py collectstatic --noinput", "Collecting static files"):
        sys.exit(1)

    # Run migrations
    if not run_command("python manage.py migrate", "Running database migrations"):
        sys.exit(1)

    # Create superuser
    print("👤 Creating admin user...")
    create_superuser_cmd = """
from django.contrib.auth import get_user_model;
User = get_user_model();
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@neth.com', 'admin123')
    print('Admin user created: admin / admin123')
else:
    print('Admin user already exists')
"""
    try:
        result = subprocess.run([sys.executable, 'manage.py', 'shell', '-c', create_superuser_cmd],
                              capture_output=True, text=True, check=True)
        print("✅ Admin user setup completed")
        print(result.stdout.strip())
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create admin user: {e}")
        print(f"Error: {e.stderr}")

    print("\n🎉 Deployment preparation complete!")
    print("\n📋 Next steps:")
    print("1. Commit all changes: git add . && git commit -m 'Ready for Railway deployment'")
    print("2. Push to GitHub: git push origin main")
    print("3. Go to https://railway.app and create new project")
    print("4. Connect your GitHub repository")
    print("5. Railway will auto-deploy your Django app")
    print("6. Add environment variables in Railway dashboard")
    print("7. Add custom domain 'neth.com' in Railway settings")
    print("\n🔐 Required Environment Variables for Railway:")
    print("- SECRET_KEY (already in .env)")
    print("- DEBUG=False")
    print("- ALLOWED_HOSTS=neth.com,www.neth.com")
    print("- DATABASE_URL (Railway provides this automatically)")
    print("\n💡 Your site will be live at: https://neth.com")

if __name__ == '__main__':
    main()