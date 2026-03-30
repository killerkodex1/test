# Heroku Deployment Command Reference

> 🚀 Use this file to quickly copy-paste commands during deployment

---

## Before You Start

```bash
# Navigate to project directory
cd "c:\Users\valla\OneDrive\Desktop\yaswitha project"

# Verify git is initialized
git status

# Verify Heroku CLI installed
heroku --version
```

---

## Quick Deploy Sequence

### 1. Login
```bash
heroku login
```
Browser will open for authentication.

### 2. Create App
```bash
heroku create your-unique-app-name
```
Replace `your-unique-app-name` with your app name (e.g., `stresspredictor-2024`)

**Save the app name for later steps:**
```
APP_NAME=your-unique-app-name
```

### 3. Generate & Set Secret Key
```bash
# Generate secret key
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the output, then:
```bash
# Set environment variables (replace YOUR_APP_NAME and SECRET_KEY)
heroku config:set SECRET_KEY='PASTE_YOUR_SECRET_KEY_HERE' -a YOUR_APP_NAME
heroku config:set DEBUG='False' -a YOUR_APP_NAME
heroku config:set ALLOWED_HOSTS='YOUR_APP_NAME.herokuapp.com' -a YOUR_APP_NAME
```

### 4. Create Database
```bash
heroku addons:create heroku-postgresql:hobby-dev -a YOUR_APP_NAME
```
Wait 30-60 seconds for database to be ready.

### 5. Deploy Code
```bash
git push heroku main
```

If you get "branch 'main' not found", try:
```bash
git push heroku master
```

### 6. Create Admin User
```bash
heroku run python manage.py createsuperuser -a YOUR_APP_NAME
```

### 7. Open App
```bash
heroku open -a YOUR_APP_NAME
```

---

## Useful One-Liner Sets

### Full Deployment (Execute After git commit)
```bash
# Set these variables first
APP_NAME=your-unique-app-name
SECRET_KEY=your-generated-secret-key

# Run these commands in order
heroku login
heroku create $APP_NAME
heroku config:set SECRET_KEY='$SECRET_KEY' -a $APP_NAME
heroku config:set DEBUG='False' -a $APP_NAME
heroku config:set ALLOWED_HOSTS='$APP_NAME.herokuapp.com' -a $APP_NAME
heroku addons:create heroku-postgresql:hobby-dev -a $APP_NAME
git push heroku main
heroku open -a $APP_NAME
```

### Post-Deployment (Execute After App is Live)
```bash
APP_NAME=your-app-name

# Create admin user
heroku run python manage.py createsuperuser -a $APP_NAME

# View logs
heroku logs -a $APP_NAME

# Check app status
heroku ps -a $APP_NAME
```

---

## Monitoring Commands

### Real-Time Logs
```bash
# Live logs (Ctrl+C to stop)
heroku logs -f -a YOUR_APP_NAME

# Logs from last hour
heroku logs --dyno=web -a YOUR_APP_NAME

# Logs with timestamps
heroku logs -t -a YOUR_APP_NAME

# Search logs for errors
heroku logs -a YOUR_APP_NAME | grep ERROR
```

### App Status
```bash
# Check if app is running
heroku ps -a YOUR_APP_NAME

# View all config variables
heroku config -a YOUR_APP_NAME

# Get specific variable
heroku config:get SECRET_KEY -a YOUR_APP_NAME

# View database info
heroku addons -a YOUR_APP_NAME

# Database stats
heroku pg:info -a YOUR_APP_NAME
```

---

## Database Management

### Database Operations
```bash
# Access database shell
heroku pg:psql -a YOUR_APP_NAME

# Show tables
\dt

# Count records
SELECT COUNT(*) FROM remote_user_employee;

# Exit database
\q
```

### Migrations
```bash
# Run migrations manually
heroku run python manage.py migrate -a YOUR_APP_NAME

# Show migration status
heroku run python manage.py showmigrations -a YOUR_APP_NAME

# Create database backup
heroku pg:backups:capture -a YOUR_APP_NAME

# List backups
heroku pg:backups -a YOUR_APP_NAME
```

### Data Management
```bash
# Create superuser
heroku run python manage.py createsuperuser -a YOUR_APP_NAME

# Reset database (⚠️ DELETES ALL DATA)
heroku pg:reset -a YOUR_APP_NAME --confirm YOUR_APP_NAME

# Import data from file
heroku pg:psql -a YOUR_APP_NAME < data.sql
```

---

## Model Operations

### Train XGBoost Model
```bash
# Train on Heroku
heroku run python train_xgboost_model.py -a YOUR_APP_NAME

# Train locally and push
python train_xgboost_model.py
git add ML_Models/model/trained_model.pkl
git commit -m "Update trained model"
git push heroku main
```

### Check Model Status
```bash
# SSH into app and check model
heroku ps:exec -a YOUR_APP_NAME

# Then in the shell:
python manage.py shell
from Remote_User.views import get_predictor, _predictor_cache
print(_predictor_cache)
```

---

## Configuration Management

### Set New Variables
```bash
heroku config:set KEY='value' -a YOUR_APP_NAME
heroku config:set KEY1='value1' KEY2='value2' -a YOUR_APP_NAME
```

### Remove Variables
```bash
heroku config:unset KEY -a YOUR_APP_NAME
heroku config:unset KEY1 KEY2 -a YOUR_APP_NAME
```

### Common Variables to Set
```bash
# Email configuration
heroku config:set EMAIL_HOST='smtp.gmail.com' -a YOUR_APP_NAME
heroku config:set EMAIL_PORT='587' -a YOUR_APP_NAME
heroku config:set EMAIL_HOST_USER='your-email@gmail.com' -a YOUR_APP_NAME
heroku config:set EMAIL_HOST_PASSWORD='your-app-password' -a YOUR_APP_NAME

# Allow additional domains
heroku config:set ALLOWED_HOSTS='app.herokuapp.com,www.app.com' -a YOUR_APP_NAME

# Toggle debug mode
heroku config:set DEBUG='True' -a YOUR_APP_NAME   # Development
heroku config:set DEBUG='False' -a YOUR_APP_NAME  # Production
```

---

## Dyno & Scaling

### Check Current Dyno
```bash
heroku ps -a YOUR_APP_NAME
# Output: web.1   up      5m  Dyno#PF  0.0%  54.8MB
```

### Scale Processes
```bash
# Scale to standard tier (paid)
heroku dyno:scale web=1:standard-1x -a YOUR_APP_NAME

# Scale back to free tier
heroku dyno:scale web=1:free -a YOUR_APP_NAME

# Scale to multiple workers
heroku dyno:scale web=2 -a YOUR_APP_NAME

# View available dyno types
heroku dyno:types
```

### Restart App
```bash
heroku restart -a YOUR_APP_NAME

# Restart specific dyno
heroku ps:restart web.1 -a YOUR_APP_NAME
```

---

## Troubleshooting

### View Detailed Errors
```bash
# Last 50 lines of logs
heroku logs -a YOUR_APP_NAME | tail -50

# Last 10 minutes of logs
heroku logs -a YOUR_APP_NAME --since 10m

# Logs from build phase
heroku logs --source=build -a YOUR_APP_NAME

# Logs from release phase (migrations)
heroku logs --source=release -a YOUR_APP_NAME

# Logs from application
heroku logs --source=app -a YOUR_APP_NAME
```

### Common Fixes
```bash
# Clear cache and redeploy
git commit --allow-empty -m "Rebuild"
git push heroku main

# Force restart
heroku restart -a YOUR_APP_NAME

# Collect static files
heroku run python manage.py collectstatic --noinput -a YOUR_APP_NAME

# Check Django configuration
heroku run python manage.py check -a YOUR_APP_NAME

# Run management command
heroku run python manage.py <command> -a YOUR_APP_NAME
```

---

## SSH & Direct Access

### Enter App Shell
```bash
# SSH into app (interactive)
heroku ps:exec -a YOUR_APP_NAME

# Run one-off command
heroku run <command> -a YOUR_APP_NAME

# Run Python shell
heroku run python manage.py shell -a YOUR_APP_NAME

# Run interactive Python shell
heroku run python manage.py shell_plus -a YOUR_APP_NAME
```

### In App Shell
```bash
# View environment
env | grep DATABASE

# Install temporary packages (won't persist)
pip install package-name

# Check Python version
python --version

# Run custom script
python myscript.py

# Exit shell
exit
```

---

## GitHub Integration

### Connect GitHub (Automatic Deploys)
```bash
# Go to app settings on Heroku dashboard
# Under "Deployment method" select GitHub
# Authorize and select repository
# Enable automatic deploys from main branch

# Command line alternative:
heroku apps:info -a YOUR_APP_NAME
```

### Deploy from GitHub
```bash
# After connecting, just push to GitHub
git push origin main

# Heroku will automatically deploy
# Check deployment status:
heroku releases -a YOUR_APP_NAME
```

---

## Domain Management

### Add Custom Domain
```bash
# Add domain (requires paid plan or credit card)
heroku domains:add www.example.com -a YOUR_APP_NAME

# View domains
heroku domains -a YOUR_APP_NAME

# Remove domain
heroku domains:remove www.example.com -a YOUR_APP_NAME
```

### SSL Certificate
```bash
# View SSL status
heroku certs -a YOUR_APP_NAME

# Automatic SSL included with Heroku
```

---

## App Management

### List All Apps
```bash
heroku apps
```

### Get App Info
```bash
heroku apps:info -a YOUR_APP_NAME
```

### Rename App
```bash
heroku apps:rename new-name -a YOUR_APP_NAME
```

### Delete App (⚠️ PERMANENT)
```bash
heroku apps:destroy -a YOUR_APP_NAME --confirm YOUR_APP_NAME
```

### View Account
```bash
heroku account
heroku account:2fa  # Enable 2FA
```

---

## Performance Monitoring

### View App Metrics
```bash
# Dyno memory usage
heroku dyno:type -a YOUR_APP_NAME

# Request metrics (dashboard only currently)
# Visit: https://dashboard.heroku.com/apps/YOUR_APP_NAME/resources
```

### Database Monitoring
```bash
# Database size
heroku pg:info -a YOUR_APP_NAME

# Row count per table
heroku pg:psql -a YOUR_APP_NAME
SELECT schemaname, tablename, pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) FROM pg_tables ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

---

## Scheduled Tasks

### Add Scheduler
```bash
heroku addons:create scheduler:standard -a YOUR_APP_NAME
```

Then in Heroku dashboard, add jobs:
- **Frequency**: Daily, hourly, etc.
- **Command**: `python manage.py train_models` or similar

### Alternative: Use APScheduler (in code)
```python
# In settings.py or a scheduled task module
from apscheduler.schedulers.background import BackgroundScheduler
from ML_Models.train import train_xgboost_model

scheduler = BackgroundScheduler()
scheduler.add_job(train_xgboost_model, trigger="cron", hour=2, minute=0)  # Run daily at 2 AM
scheduler.start()
```

---

## Environment Variables Template

Save as `.env` or use `heroku config:set`:

```bash
SECRET_KEY='your-secret-key-here'
DEBUG='False'
ALLOWED_HOSTS='your-app.herokuapp.com,www.your-app.com'
DATABASE_URL='postgres://user:password@host:5432/dbname'  # Auto-set by Heroku
SECURE_SSL_REDIRECT='True'
SESSION_COOKIE_SECURE='True'
CSRF_COOKIE_SECURE='True'
```

---

## Quick Copy-Paste Commands

```bash
# Replace YOUR_APP_NAME with your actual app name

# Check everything is working
heroku logs -a YOUR_APP_NAME | tail -20
heroku ps -a YOUR_APP_NAME
heroku config -a YOUR_APP_NAME

# Update code after making changes
git add .
git commit -m "Update app"
git push heroku main

# Train model
heroku run python train_xgboost_model.py -a YOUR_APP_NAME

# Access database
heroku pg:psql -a YOUR_APP_NAME

# View admin panel
# https://YOUR_APP_NAME.herokuapp.com/admin/
```

---

## Useful Links

- **Heroku Dashboard**: https://dashboard.heroku.com/
- **Heroku CLI Docs**: https://devcenter.heroku.com/articles/heroku-cli
- **Heroku Statuspage**: https://status.heroku.com/

---

**Pro Tip**: Save this file as a bookmark or create an alias:
```bash
alias heroku-logs='heroku logs -f -a YOUR_APP_NAME'
alias heroku-shell='heroku run python manage.py shell -a YOUR_APP_NAME'
```

**Replace YOUR_APP_NAME with your actual app name in all commands!**
