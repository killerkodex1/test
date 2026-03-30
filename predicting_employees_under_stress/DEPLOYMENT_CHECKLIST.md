# 🚀 HEROKU DEPLOYMENT CHECKLIST

Complete this checklist step-by-step to deploy StressPredictor to Heroku.

---

## Pre-Deployment Setup

- [ ] **Install Heroku CLI**
  - Download from: https://devcenter.heroku.com/articles/heroku-cli
  - Verify: `heroku --version` shows a version number

- [ ] **Verify Git is installed**
  - Verify: `git --version` shows a version number

- [ ] **Create a Heroku account**
  - Sign up at: https://www.heroku.com
  - Free tier available

- [ ] **Read this entire checklist**
  - Don't skip steps

---

## Deployment Steps

### 1. Authentication
- [ ] Run: `heroku login`
- [ ] Browser opens and you authenticate
- [ ] Terminal shows: `Logged in as your-email@example.com`

### 2. Generate Secret Key
- [ ] Copy this command and run it in PowerShell:
  ```
  python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
  ```
- [ ] **Save the output** (long random string) somewhere safe

### 3. Create Heroku App
- [ ] Run: `heroku create your-app-name`
  - Replace `your-app-name` with something like `stresspredictor-2024`
  - Or leave blank for auto-generated name
- [ ] **Save: App Name**: ________________
- [ ] **Save: Heroku URL**: https://__________.herokuapp.com

### 4. Set Environment Variables
- [ ] Run (substitute your values):
  ```
  heroku config:set SECRET_KEY='paste-key-from-step-2' -a YOUR_APP_NAME
  ```
  
- [ ] Run:
  ```
  heroku config:set DEBUG='False' -a YOUR_APP_NAME
  ```

- [ ] Run:
  ```
  heroku config:set ALLOWED_HOSTS='YOUR_APP_NAME.herokuapp.com' -a YOUR_APP_NAME
  ```

- [ ] Verify: `heroku config -a YOUR_APP_NAME`
  - Should show all 3 variables

### 5. Add PostgreSQL Database
- [ ] Run (choose one):
  - **Free**: `heroku addons:create heroku-postgresql:hobby-dev -a YOUR_APP_NAME`
  - **Paid**: `heroku addons:create heroku-postgresql:standard-0 -a YOUR_APP_NAME`

- [ ] Verify: `heroku config -a YOUR_APP_NAME`
  - Should show `DATABASE_URL` variable

### 6. Initialize Git Repository
- [ ] Navigate to project folder:
  ```
  cd "c:\Users\valla\OneDrive\Desktop\yaswitha project\predicting_employees_under_stress"
  ```

- [ ] Check git status:
  ```
  git status
  ```

- [ ] If not initialized:
  ```
  git init
  git add .
  git commit -m "Initial commit for Heroku deployment"
  ```

- [ ] Add Heroku remote:
  ```
  heroku git:remote -a YOUR_APP_NAME
  ```

### 7. Deploy Code to Heroku
- [ ] Run:
  ```
  git push heroku main
  ```
  
  If that fails (main branch doesn't exist), run:
  ```
  git push heroku master
  ```

- [ ] Wait for deployment to complete
- [ ] Should see: `Launching... Released v3`
- [ ] App URL displayed in console

### 8. Initialize Database
- [ ] Run:
  ```
  heroku run python manage.py migrate -a YOUR_APP_NAME
  ```

- [ ] Should complete without errors

### 9. Optional: Create Admin User
- [ ] Run:
  ```
  heroku run python manage.py createsuperuser -a YOUR_APP_NAME
  ```

- [ ] Follow prompts:
  - Username: admin
  - Email: your-email@example.com
  - Password: (strong password)

### 10. Optional: Train ML Model
- [ ] Run:
  ```
  heroku run python train_xgboost_model.py -a YOUR_APP_NAME
  ```

- [ ] Wait for completion (few minutes)

### 11. Collect Static Files
- [ ] Run:
  ```
  heroku run python manage.py collectstatic --no-input -a YOUR_APP_NAME
  ```

### 12. Open Your App
- [ ] Run:
  ```
  heroku open -a YOUR_APP_NAME
  ```

  OR manually go to:
  ```
  https://YOUR_APP_NAME.herokuapp.com
  ```

- [ ] **Verify app loads** (may take 10-30 seconds on first load)
- [ ] See landing page ✅

---

## Testing

After deployment, test these features:

### Test 1: Access Landing Page
- [ ] Go to: https://YOUR_APP_NAME.herokuapp.com
- [ ] See: Landing page loads
- [ ] See: Navigation menu visible
- [ ] See: CSS and images loaded

### Test 2: Employee Login
- [ ] Click: "Employee Login"
- [ ] See: Login page loads
- [ ] Try: Register new employee account
- [ ] Try: Login with account

### Test 3: Make Prediction
- [ ] Go to: Employee Dashboard (after login)
- [ ] Click: "Get Prediction"
- [ ] Fill: Employee form
- [ ] Click: "Predict"
- [ ] See: Result page with prediction

### Test 4: Admin Access
- [ ] Go to: https://YOUR_APP_NAME.herokuapp.com/admin
- [ ] Login: with superuser credentials from Step 9
- [ ] See: Django admin panel

### Test 5: Public Submission
- [ ] Go to: https://YOUR_APP_NAME.herokuapp.com
- [ ] Click: "Submit Employee Details"
- [ ] Fill: Form with test data
- [ ] Click: "Get Prediction"
- [ ] See: Prediction result
- [ ] See: Employee ID generated

---

## Monitoring

### View Logs
- [ ] Run: `heroku logs -t -a YOUR_APP_NAME`
- [ ] Monitor for errors
- [ ] Press: Ctrl+C to stop

### Check App Status
- [ ] Run: `heroku ps -a YOUR_APP_NAME`
- [ ] Should show: `web.1` running

### View Configuration
- [ ] Run: `heroku config -a YOUR_APP_NAME`
- [ ] Verify all variables are set

---

## Troubleshooting

If something goes wrong:

### App Won't Load or Crashes
1. [ ] Check logs: `heroku logs -a YOUR_APP_NAME`
2. [ ] Look for red error messages
3. [ ] Common fixes:
   - [ ] Run migrations: `heroku run python manage.py migrate -a YOUR_APP_NAME`
   - [ ] Collect static: `heroku run python manage.py collectstatic --no-input -a YOUR_APP_NAME`
   - [ ] Check SECRET_KEY is set: `heroku config -a YOUR_APP_NAME | findstr SECRET_KEY`

### Migrations Fail
- [ ] Check database: `heroku pg:info -a YOUR_APP_NAME`
- [ ] Recreate database: Contact Heroku support or delete and recreate addon

### Static Files Not Loading
- [ ] Run: `heroku run python manage.py collectstatic --no-input -a YOUR_APP_NAME`
- [ ] Restart: `heroku restart -a YOUR_APP_NAME`

### Out of Memory
- [ ] Upgrade dyno: `heroku ps:type web=standard-1x -a YOUR_APP_NAME`
- [ ] Check: `heroku ps -a YOUR_APP_NAME`

### Need SSH Access
- [ ] Run: `heroku run bash -a YOUR_APP_NAME`
- [ ] Explore logs, configs, database

---

## Post-Deployment

- [ ] Save your app URL somewhere
- [ ] Share: `https://YOUR_APP_NAME.herokuapp.com`
- [ ] Monitor daily: `heroku logs -t -a YOUR_APP_NAME`
- [ ] Plan upgrades if needed (free tier limitations)

---

## Important Notes

⚠️ **Free Tier Limitations:**
- App sleeps after 30 minutes of inactivity
- 550 free dyno hours per month
- PostgreSQL hobby-dev limited to 10,000 rows
- No automatic backups

💡 **For Production:**
- Upgrade to Eco plan ($5/month) for higher limits
- Use Standard PostgreSQL for larger databases
- Set up automatic backups
- Monitor apps regularly

---

## Quick Reference Commands

```bash
# General
heroku login                                        # Login
heroku create app-name                              # Create app
heroku info -a APP_NAME                            # App info
heroku open -a APP_NAME                            # Open in browser

# Configuration
heroku config -a APP_NAME                          # View variables
heroku config:set KEY='VALUE' -a APP_NAME          # Set variable
heroku config:unset KEY -a APP_NAME                # Remove variable

# Database
heroku pg:info -a APP_NAME                         # DB info
heroku pg:psql -a APP_NAME                         # Access database
heroku addons -a APP_NAME                          # View add-ons

# Deployment
git push heroku main                               # Deploy
heroku run python manage.py migrate -a APP_NAME    # Run migrations
heroku run python manage.py createsuperuser        # Create admin

# Monitoring
heroku logs -t -a APP_NAME                         # View logs
heroku ps -a APP_NAME                              # View processes
heroku ps:scale web=1 -a APP_NAME                  # Scale dynos

# Management
heroku restart -a APP_NAME                         # Restart app
heroku run bash -a APP_NAME                        # SSH access
heroku apps:destroy --app APP_NAME                 # Delete app
```

---

## Success Indicators ✅

You'll know deployment succeeded when:

✅ `git push heroku main` completes with `Released v3`  
✅ `heroku logs -a APP_NAME` shows no red errors  
✅ `heroku ps -a APP_NAME` shows `web.1 running`  
✅ Browser loads: https://YOUR_APP_NAME.herokuapp.com  
✅ App title and styling visible  
✅ Employee form submissions work  
✅ Predictions generate successfully

---

## Next Steps

After successful deployment:

1. Test all features thoroughly
2. Share your app URL with others
3. Monitor logs for errors
4. Plan scalability if usage grows
5. Set up backup strategy
6. Consider upgrading to paid plan for reliability

---

**Congratulations on deploying to Heroku! 🎉**

Questions? See:
- Heroku Status: https://status.heroku.com
- Heroku Docs: https://devcenter.heroku.com
- Django Docs: https://docs.djangoproject.com

---

**Date Deployed**: ________________  
**App URL**: https://________________.herokuapp.com  
**Deployment Status**: ✅ Successful / ❌ Failed  
**Notes**: ____________________________________________________________
