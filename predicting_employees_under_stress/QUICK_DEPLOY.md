# 🚀 QUICK DEPLOYMENT GUIDE (5 Minutes)

**Prerequisites:** Heroku CLI installed + Git installed + Free Heroku account

---

## Command-by-Command Deployment

Copy and run these commands one by one in PowerShell. Replace placeholders with your values.

### Step 1: Login
```bash
heroku login
```
**Browser opens → Log in with Heroku account → Return to terminal**

---

### Step 2: Create Secret Key
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
**Copy the output (long random string)**

---

### Step 3: Create App
```bash
heroku create YOUR_APP_NAME
```
Replace `YOUR_APP_NAME` with unique name like `stresspredictor-test` or leave blank.

**Save the app name and URL shown in output**

---

### Step 4: Set Environment Variables
```bash
heroku config:set SECRET_KEY='PASTE_SECRET_FROM_STEP_2' -a YOUR_APP_NAME
heroku config:set DEBUG='False' -a YOUR_APP_NAME
heroku config:set ALLOWED_HOSTS='YOUR_APP_NAME.herokuapp.com' -a YOUR_APP_NAME
```

---

### Step 5: Add Database
```bash
heroku addons:create heroku-postgresql:hobby-dev -a YOUR_APP_NAME
```

---

### Step 6: Deploy Code
```bash
cd "c:\Users\valla\OneDrive\Desktop\yaswitha project\predicting_employees_under_stress"
git init
git add .
git commit -m "Deploy to Heroku"
heroku git:remote -a YOUR_APP_NAME
git push heroku main
```

If `main` branch error, try: `git push heroku master`

---

### Step 7: Run Migrations
```bash
heroku run python manage.py migrate -a YOUR_APP_NAME
```

---

### Step 8: Open App
```bash
heroku open -a YOUR_APP_NAME
```

**Your app is now LIVE! 🎉**

---

## Common Values Guide

| What to Replace | Where to Get It | Example |
|-----------------|-----------------|---------|
| `YOUR_APP_NAME` | Create in Step 3 | `stresspredictor-2024` |
| `SECRET_KEY` | Generate in Step 2 | `q-wren!3x0&1-m2s4...` |
| `.herokuapp.com` | Added by Heroku | `stresspredictor-2024.herokuapp.com` |

---

## Verify Deployment Success

Run these commands:

```bash
# Should show app info
heroku info -a YOUR_APP_NAME

# Should show 3 config variables
heroku config -a YOUR_APP_NAME

# Should show DATABASE_URL
heroku config -a YOUR_APP_NAME | findstr DATABASE_URL

# Should show web.1 running
heroku ps -a YOUR_APP_NAME

# Browse to your URL
https://YOUR_APP_NAME.herokuapp.com
```

---

## If Something Goes Wrong

Check logs:
```bash
heroku logs -t -a YOUR_APP_NAME
```

Common fixes:
```bash
# Reset migrations
heroku run python manage.py migrate --fake-initial -a YOUR_APP_NAME

# Collect static files
heroku run python manage.py collectstatic --no-input -a YOUR_APP_NAME

# Restart app
heroku restart -a YOUR_APP_NAME
```

---

## Test Your Live App

1. Open: https://YOUR_APP_NAME.herokuapp.com
2. Click: "Submit Employee Details" (no login needed)
3. Fill form with test data
4. Click: "Get Prediction"
5. See prediction result ✅

---

## Key Facts

- **URL**: https://YOUR_APP_NAME.herokuapp.com (free SSL)
- **Database**: PostgreSQL (10,000 rows free limit)
- **Auto-sleep**: Free tier sleeps after 30 min inactivity
- **Upgrade later**: Scale to paid plan anytime

---

## Optional: Admin Panel Access

Create admin user:
```bash
heroku run python manage.py createsuperuser -a YOUR_APP_NAME
```

Access at: https://YOUR_APP_NAME.herokuapp.com/admin

---

## View Production Logs

Real-time monitoring:
```bash
heroku logs -t -a YOUR_APP_NAME
```

Last 30 logs:
```bash
heroku logs -a YOUR_APP_NAME
```

---

**That's it! Your app is live on Heroku! 🎊**

For detailed help, see: `STEP_BY_STEP_DEPLOYMENT.md`
