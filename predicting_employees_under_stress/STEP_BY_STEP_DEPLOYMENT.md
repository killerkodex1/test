# Complete Heroku Deployment Steps - Execute These One By One

## Prerequisites Check

Verify you have everything installed:

```bash
# Check Heroku CLI
heroku --version

# Check Git
git git --version

# Check Python
python --version
```

All three should return version numbers. ✅

---

## STEP 1: Login to Heroku

```bash
heroku login
```

This will open your browser. Log in with your Heroku credentials.

**Expected Output:**
```
Opening browser to https://...
Logging in... done
Logged in as your-email@example.com
```

✅ **If successful**: Continue to Step 2

---

## STEP 2: Generate a Secure SECRET_KEY

Run this Python command to generate a secure key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

**Copy the output** - you'll need it in Step 4.

Example output:
```
q-wren!3x0&1-m2s4t6y8j0k2l4-n6p8q0r2s4-t6u8v0w2
```

✅ Save this in a notepad file

---

## STEP 3: Create a Heroku App

```bash
heroku create your-app-name
```

Replace `your-app-name` with something unique (e.g., `stresspredictor-2024`)

**If name is taken**, Heroku will suggest an available one.

**Expected Output:**
```
Creating app... done, ⬢ your-app-name
https://your-app-name.herokuapp.com/ | https://git.heroku.com/your-app-name.git
```

✅ **Save your app name** - you'll use it in all remaining steps

---

## STEP 4: Configure Environment Variables

Replace `YOUR_APP_NAME` with your actual app name from Step 3:

```bash
# Set SECRET_KEY (paste the key from Step 2)
heroku config:set SECRET_KEY='paste-the-key-from-step-2-here' -a YOUR_APP_NAME

# Set DEBUG to False (IMPORTANT for production)
heroku config:set DEBUG='False' -a YOUR_APP_NAME

# Set ALLOWED_HOSTS
heroku config:set ALLOWED_HOSTS='YOUR_APP_NAME.herokuapp.com' -a YOUR_APP_NAME
```

**Example:**
```bash
heroku config:set SECRET_KEY='q-wren!3x0&1-m2s4t6y8j0k2l4-n6p8q0r2s4-t6u8v0w2' -a stresspredictor-2024
heroku config:set DEBUG='False' -a stresspredictor-2024
heroku config:set ALLOWED_HOSTS='stresspredictor-2024.herokuapp.com' -a stresspredictor-2024
```

**Expected Output:**
```
Setting DEBUG and restarting ⬢ stresspredictor-2024... done, v3
```

✅ **Verify settings:**
```bash
heroku config -a YOUR_APP_NAME
```

---

## STEP 5: Add PostgreSQL Database

```bash
heroku addons:create heroku-postgresql:hobby-dev -a YOUR_APP_NAME
```

**Expected Output:**
```
Creating heroku-postgresql:hobby-dev on ⬢ stresspredictor-2024... free
Database has been created and is available
```

This automatically sets `DATABASE_URL` environment variable.

✅ **Verify database was added:**
```bash
heroku config -a YOUR_APP_NAME | findstr DATABASE_URL
```

---

## STEP 6: Push Code to Heroku

First, initialize git if not already done:

```bash
cd c:\Users\valla\OneDrive\Desktop\yaswitha\ project\predicting_employees_under_stress
git init
```

Add and commit all files:

```bash
git add .
git commit -m "Initial commit for Heroku deployment"
```

Add Heroku as a remote:

```bash
heroku git:remote -a YOUR_APP_NAME
```

Deploy to Heroku:

```bash
git push heroku main
```

If you're on `master` branch instead:
```bash
git push heroku master
```

**Expected Output:**
```
Enumerating objects: 45, done.
Counting objects: 100% (45/45), done.
Delta compression using up to 8 threads
Compressing objects: 100% (42/42), done.
Writing objects: 100% (45/45), 3.45 MiB | 5.23 MiB/s, done.
Total 45 (delta 23), reused 0 (delta 0), pack-reused 0

remote: Building source:
remote: -----> Building on the Heroku-20 stack
remote: -----> Using buildpack: heroku/python
...
remote: -----> Launching...
remote:        Released v3
remote: https://stresspredictor-2024.herokuapp.com/ deployed to Heroku
```

✅ **Deployment successful!**

---

## STEP 7: Run Django Migrations

```bash
heroku run python manage.py migrate -a YOUR_APP_NAME
```

**Expected Output:**
```
Running python manage.py migrate on ⬢ stresspredictor-2024... up, run.1234
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, Remote_User, Service_Provider
Running migrations:
  Applying ... OK
  ...
```

✅ **Database is ready!**

---

## STEP 8: Create Django Superuser (Optional - for Admin Access)

```bash
heroku run python manage.py createsuperuser -a YOUR_APP_NAME
```

Follow the prompts to create an admin user:
- Username: admin
- Email: your-email@example.com
- Password: (create a strong password)

---

## STEP 9: Train ML Model (Optional)

If you want to train the model with your dataset:

```bash
heroku run python train_xgboost_model.py -a YOUR_APP_NAME
```

This may take a few minutes. You'll see:
```
📚 Loading Employee Dataset...
✓ Loaded 5000 employee records

🤖 Training XGBoost model...
✅ Model Training Complete!
   Accuracy:  0.9545 (95.45%)
   ...
```

---

## STEP 10: Collect Static Files

```bash
heroku run python manage.py collectstatic --no-input -a YOUR_APP_NAME
```

This prepares CSS, JavaScript, and image files for production.

---

## 🎉 STEP 11: Access Your Live App!

### Option 1: Open in Browser (Easiest)
```bash
heroku open -a YOUR_APP_NAME
```

### Option 2: Manual URL
```
https://YOUR_APP_NAME.herokuapp.com
```

**Your app should now be live! 🚀**

---

## 📋 Testing Your Deployment

1. Go to `https://YOUR_APP_NAME.herokuapp.com`
2. You should see the landing page
3. Test the employee form by submitting data
4. Verify predictions are working

---

## 🔍 Monitor Your App

### View Live Logs
```bash
heroku logs -t -a YOUR_APP_NAME
```

Press `Ctrl+C` to stop viewing logs.

### View App Info
```bash
heroku info -a YOUR_APP_NAME
```

### Check Processes
```bash
heroku ps -a YOUR_APP_NAME
```

---

## ❌ Troubleshooting

### App Crashes After Deployment

Check logs for errors:
```bash
heroku logs -a YOUR_APP_NAME
```

Look for error messages. Common issues:

**Error: "ModuleNotFoundError"**
- Solution: Dependencies might not have installed properly
- Run: `heroku run pip install -r requirements.txt -a YOUR_APP_NAME`

**Error: "psycopg2 connection refused"**
- Solution: Database wasn't initialized
- Run: `heroku run python manage.py migrate -a YOUR_APP_NAME`

**Error: "ALLOWED_HOSTS"**
- Solution: Set environment variable
- Run: `heroku config:set ALLOWED_HOSTS='YOUR_APP_NAME.herokuapp.com' -a YOUR_APP_NAME`

### Static Files Not Loading (CSS/JS)

```bash
heroku run python manage.py collectstatic --no-input -a YOUR_APP_NAME
```

### Database Full

Upgrade from hobby-dev to standard plan:
```bash
heroku addons:destroy heroku-postgresql:hobby-dev -a YOUR_APP_NAME
heroku addons:create heroku-postgresql:standard-0 -a YOUR_APP_NAME
```

### Out of Memory

Increase dyno size:
```bash
heroku ps:type web=standard-1x -a YOUR_APP_NAME
```

---

## 📊 Useful Commands Summary

```bash
# View remote URL
heroku info -a YOUR_APP_NAME

# Scale dynos
heroku ps:scale web=1 -a YOUR_APP_NAME

# View database
heroku pg:psql -a YOUR_APP_NAME

# SSH into app
heroku run bash -a YOUR_APP_NAME

# Restart app
heroku restart -a YOUR_APP_NAME

# View config variables
heroku config -a YOUR_APP_NAME

# Delete app
heroku apps:destroy --app YOUR_APP_NAME
```

---

## 💰 Pricing

- **Free Tier**: 550 free dyno hours/month, sleeps after 30 min inactivity
- **Eco**: $5/month (1000 dyno hours, doesn't sleep)
- **Basic**: $50/month (24/7 availability, standard resources)

---

## ✅ Deployment Checklist

- [ ] Heroku CLI installed
- [ ] Git installed
- [ ] SECRET_KEY generated
- [ ] App created on Heroku
- [ ] Environment variables set
- [ ] PostgreSQL database added
- [ ] Code pushed to Heroku
- [ ] Migrations run
- [ ] Static files collected
- [ ] App tested in browser
- [ ] Logs show no errors

---

**Congratulations! Your app is now live on Heroku! 🎉**

For more help, check:
- [Heroku Python Documentation](https://devcenter.heroku.com/articles/getting-started-with-python)
- [Django Deployment Guide](https://docs.djangoproject.com/en/4.2/howto/deployment/)
