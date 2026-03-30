# Heroku Deployment Troubleshooting Guide

## Common Issues & Solutions

### 1. Authentication & Login Issues

#### Problem: `heroku: command not found`
**Solution:**
```bash
# Install Heroku CLI
# Windows: https://cli-assets.heroku.com/branches/main/heroku-windows-x64.exe
# Mac: brew tap heroku/brew && brew install heroku
# Linux: curl https://cli-assets.heroku.com/install.sh | sh

# Verify installation
heroku --version
```

#### Problem: `Error: Invalid credentials provided`
**Solution:**
```bash
# Clear cached credentials
heroku logout
heroku login   # Follow browser authentication
```

---

### 2. App Creation Issues

#### Problem: `App name is already taken`
**Solution:**
```bash
# Use a unique app name
heroku create my-unique-app-name-20240114

# Or let Heroku generate one
heroku create   # Generates random name like "morning-wild-54321"
```

#### Problem: `You have reached the limit of apps`
**Solution:**
- Upgrade Heroku account (free tier limited to 5 apps)
- Delete unused apps: `heroku apps:destroy -a app-name --confirm app-name`

---

### 3. Configuration Issues

#### Problem: `heroku config:set: Not a valid key name`
**Solution:**
```bash
# Use correct quotes and syntax
heroku config:set SECRET_KEY='your-key-here' -a app-name

# Verify config was set
heroku config -a app-name
```

#### Problem: `DATABASE_URL is not set`
**Solution:**
```bash
# Re-add PostgreSQL database
heroku addons:create heroku-postgresql:hobby-dev -a app-name

# Verify attachment
heroku config -a app-name | grep DATABASE_URL
```

---

### 4. Deployment Issues

#### Problem: `Git: fatal - not a git repository`
**Solution:**
```bash
# Initialize git in project directory
cd your-project-folder
git init
git add .
git commit -m "Initial commit"

# Then add Heroku remote
heroku git:remote -a app-name
```

#### Problem: `Permission denied (publickey)`
**Solution:**
```bash
# Add SSH key to Heroku
heroku auth:login    # or use web authentication
ssh-keygen -t rsa    # If you need to generate new key
heroku keys:add      # Add your public key
```

#### Problem: `push rejected - failed to compile Django app`
**Solution:**
1. Check Procfile syntax:
```bash
cat Procfile
# Should be: web: gunicorn predicting_employees_under_stress.wsgi
```

2. Check requirements.txt for issues:
```bash
pip install -r requirements.txt  # Test locally first
```

3. View detailed build logs:
```bash
heroku logs --source=api -a app-name | head -50
```

---

### 5. Migration Issues

#### Problem: `Running release command 'python manage.py migrate'`
**Solution:**
```bash
# Run manually if release fails
heroku run python manage.py migrate -a app-name

# Check migration status
heroku run python manage.py showmigrations -a app-name

# Rollback migration if needed
heroku run python manage.py migrate appname previous -a app-name
```

#### Problem: `ProgrammingError: relation does not exist`
**Solution:**
```bash
# Database tables not created - run migrations again
heroku run python manage.py migrate --noinput -a app-name

# Create superuser while you're at it
heroku run python manage.py createsuperuser -a app-name
```

---

### 6. Static Files Issues

#### Problem: `Static files not loading (404 errors)`
**Solution:**
```bash
# Collect static files manually
heroku run python manage.py collectstatic --noinput -a app-name

# Check STATICFILES_STORAGE setting in settings.py
# Should be: 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Verify .htaccess or headers
heroku config -a app-name | grep STATIC
```

#### Problem: `DisallowedHost at /admin/`
**Solution:**
```bash
# Update ALLOWED_HOSTS
heroku config:set ALLOWED_HOSTS='app-name.herokuapp.com' -a app-name

# Or set it to multiple domains
heroku config:set ALLOWED_HOSTS='app-name.herokuapp.com,www.app-name.com' -a app-name
```

---

### 7. Database Issues

#### Problem: `FATAL: terminating connection due to administrator command`
**Solution:**
```bash
# Database hit row limit (10,000 for hobby tier)
# Clean old data or upgrade plan

# Upgrade to standard tier
heroku addons:upgrade heroku-postgresql:premium-0 -a app-name

# Or delete and recreate
heroku addons:destroy heroku-postgresql -a app-name --confirm
heroku addons:create heroku-postgresql:hobby-dev -a app-name
```

#### Problem: `django.db.utils.OperationalError: could not connect to server`
**Solution:**
```bash
# Check database status
heroku addons -a app-name

# Restart database
heroku pg:restart -a app-name

# Check connection string
heroku config:get DATABASE_URL -a app-name
```

---

### 8. App Runtime Issues

#### Problem: `Error H10 - App crashed`
**Solution:**
```bash
# Check most recent logs
heroku logs -a app-name | tail -20

# Get detailed stack trace
heroku logs -a app-name --dyno web

# Restart app
heroku restart -a app-name
```

#### Problem: `Error R14 - Memory limit exceeded`
**Solution:**
```bash
# Upgrade dyno type
heroku dyno:scale web=1:standard-1x -a app-name

# Or optimize code (reduce model size, cache queries)
# Monitor memory usage
heroku logs -a app-name | grep "Memory Usage"
```

#### Problem: `Timeout - process exceeded maximum run time of 30 seconds`
**Solution:**
```bash
# If it's a release command (migrations), run separately
heroku config:set DYNO=release -a app-name

# Run long-running tasks manually
heroku run bash -a app-name
# Then: python manage.py migrate

# For predictions, check model loading time
python manage.py shell_plus
>>> from Remote_User.views import get_predictor
>>> import time; start = time.time(); p = get_predictor(); print(time.time()-start)
```

---

### 9. Performance Issues

#### Problem: `App is very slow after deployment`
**Solution:**
```bash
# Check if model is cached properly
heroku run python manage.py shell -a app-name
>>> from Remote_User.views import get_predictor, _predictor_cache
>>> print(_predictor_cache)
# Should show: {'instance': <StressPredictor>, 'model_loaded': True}

# Monitor database queries
heroku run python manage.py shell_plus -a app-name
>>> from django.db import connection
>>> from django.db import reset_queries
>>> from Service_Provider.views import analytics
>>> # Make a request through the browser, then:
>>> from django.test.utils import CaptureQueriesContext
>>> queries = connection.queries
>>> len(queries)  # Should be small

# Monitor app activity
heroku logs -a app-name --tail
```

#### Problem: `Predictions taking too long`
**Solution:**
```bash
# Check if XGBoost model is loaded efficiently
# Model should load once at startup, not per prediction

# Verify using SSH
heroku ps:exec -a app-name
# Then monitor: tail -f /tmp/logs

# Or check timing by adding logging
# View in logs: heroku logs -a app-name | grep "Prediction time"
```

---

### 10. Model Training Issues

#### Problem: `heroku run python train_xgboost_model.py` times out
**Solution:**
```bash
# Train model locally and push
python train_xgboost_model.py

# OR run with timeout on a Standard dyno
heroku dyno:scale web=1:standard-1x -a app-name
heroku run python train_xgboost_model.py --exit-code -a app-name

# OR use heroku scheduler for periodic training
heroku addons:create scheduler:standard -a app-name
# Then in Heroku dashboard: add job "python train_xgboost_model.py" at desired interval
```

---

### 11. File Upload & Media Issues

#### Problem: `Media files not persisting`
**Solution:**
```bash
# Heroku doesn't have persistent file system
# Use AWS S3 or similar cloud storage

# For now, configure local folder:
# settings.py should have:
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Note: Files will be deleted when dyno restarts
```

---

## Debugging Commands Reference

```bash
# View all logs (last 100 lines)
heroku logs -a app-name

# Follow logs in real-time
heroku logs -a app-name --tail

# Logs from specific process
heroku logs -a app-name --dyno web

# Logs with timestamps
heroku logs -a app-name -t

# Search logs
heroku logs -a app-name | grep "ERROR"

# View all environment variables
heroku config -a app-name

# Get specific variable
heroku config:get SECRET_KEY -a app-name

# View running processes
heroku ps -a app-name

# Restart app
heroku restart -a app-name

# SSH into app
heroku ps:exec -a app-name

# Run one-off command
heroku run python manage.py shell -a app-name

# View database
heroku pg:psql -a app-name

# Database info
heroku addons -a app-name

# Check app status
heroku status

# View account info
heroku account
```

---

## Performance Monitoring

### Enable Logging
```bash
# In Django shell
heroku run python manage.py shell -a app-name

>>> from django.conf import settings
>>> settings.DEBUG = True
>>> settings.LOGGING['level'] = 'DEBUG'
```

### Monitor Memory & CPU
```bash
# Through Heroku dashboard (Resources tab)
# Or via CLI
heroku stats -a app-name
```

### Track Errors
```bash
# Install Sentry for error tracking (optional)
heroku addons:create sentry:f1 -a app-name
```

---

## Useful Links

- **Heroku Dashboard**: https://dashboard.heroku.com/apps
- **Heroku CLI Docs**: https://devcenter.heroku.com/articles/heroku-cli
- **Django on Heroku**: https://devcenter.heroku.com/articles/getting-started-with-django
- **PostgreSQL on Heroku**: https://devcenter.heroku.com/articles/heroku-postgresql
- **Procfile Reference**: https://devcenter.heroku.com/articles/procfile
- **Environment Variables**: https://devcenter.heroku.com/articles/config-vars

---

## Emergency Commands

```bash
# Destroy app (CAREFUL!)
heroku apps:destroy -a app-name --confirm app-name

# Remove add-on
heroku addons:destroy heroku-postgresql:hobby-dev -a app-name --confirm

# Drain database (delete all data)
heroku pg:reset DATABASE -a app-name --confirm app-name

# Scale up dyno (pay attention!)
heroku dyno:scale web=1:standard-1x -a app-name

# Scale back to free tier
heroku dyno:scale web=1:free -a app-name
```

---

## Getting Help

1. **Check Heroku Status**: https://status.heroku.com/
2. **View Error Logs**: `heroku logs -a app-name --since 30m`
3. **Heroku Support**: https://help.heroku.com/
4. **Django Documentation**: https://docs.djangoproject.com/
5. **Stack Overflow**: Tag with `heroku` and `django`

---

**Last Updated**: January 2024
**For**: StressPredictor Django Project with XGBoost ML Model
