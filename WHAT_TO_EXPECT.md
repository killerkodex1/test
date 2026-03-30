# What to Expect During Deployment

## Pre-Deployment Checklist (Do These First)

- [ ] **Git repository initialized**: `git init` && `git add .` && `git commit -m "Initial commit"`
- [ ] **Heroku CLI installed**: `heroku --version` returns a version number
- [ ] **Heroku account created**: Free account at https://signup.heroku.com/
- [ ] **All project files committed**: `git status` shows "working tree clean"
- [ ] **requirements.txt updated**: Contains gunicorn, whitenoise, psycopg2-binary, dj-database-url
- [ ] **Procfile exists**: In project root, contains `web: gunicorn predicting_employees_under_stress.wsgi`
- [ ] **runtime.txt exists**: Contains Python version (3.11.8)
- [ ] **Django check passes**: `python manage.py check` returns "0 issues"

---

## Step-by-Step Deployment Process

### Step 1: Heroku Login
```bash
heroku login
```
**What to expect:**
- Browser window opens to login page
- Enter your Heroku email and password
- Browser confirms login
- Terminal shows "Logged in as your-email@example.com"
- ⏱️ **Time**: 30 seconds

---

### Step 2: Create Heroku App
```bash
heroku create your-app-name
```
**What to expect:**
```
Creating ⣾ ... done
https://your-app-name.herokuapp.com/ | https://git.heroku.com/your-app-name.git
```
- Heroku remote automatically added to git
- You can now push code to `heroku` remote
- ⏱️ **Time**: 10 seconds
- 💾 **Note**: If you skip app name, Heroku generates one (e.g., `morning-wild-54321`)

---

### Step 3: Generate Secret Key
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
**What to expect:**
```
gr8p@_-o=)^(1a&=b%^8c1$8r8k#*a7-8e#9p-8g#h8i#9j
```
- Long random string appears
- ✏️ **Copy this**: You'll need it for the next step

---

### Step 4: Set Environment Variables
```bash
heroku config:set SECRET_KEY='paste-your-key-here' -a your-app-name
heroku config:set DEBUG=False -a your-app-name
heroku config:set ALLOWED_HOSTS='your-app-name.herokuapp.com' -a your-app-name
```
**What to expect:**
```
Setting config vars and restarting your-app-name... done
SECRET_KEY: gr8p@_-o=)^(1a&=b%^8c1$8r8k#*a7-8e#9p-8g#h8i#9j
```
- Each command shows confirmation
- Variables are stored securely on Heroku
- ⏱️ **Time**: 3-5 seconds total

---

### Step 5: Add PostgreSQL Database
```bash
heroku addons:create heroku-postgresql:hobby-dev -a your-app-name
```
**What to expect:**
```
Creating heroku-postgresql:hobby-dev on ⣾... done, pending
The database should be available in 3-5 minutes.
DatabaseProvider=postgresql
  postgresql-xxxxx-xxxxx attached as DATABASE_URL
```
- PostgreSQL add-on provisioned
- `DATABASE_URL` automatically created
- 💾 **Important**: Free tier has 10,000 row limit
- ⏱️ **Time**: 30-60 seconds (may take up to 5 minutes to be fully ready)

---

### Step 6: Push Code to Heroku
```bash
git push heroku main
```
**What to expect:**
```
Enumerating objects: 427, done.
Counting objects: 100% (427/427), done.
Delta compression using up to 8 threads
Compressing objects: 100% (312/312), done.
Writing objects: 100% (427/427), 2.34 MiB | 1.45 MiB/s, done.
...
-----> Building on the Heroku-20 stack
-----> Using buildpack: python
-----> Python app detected
-----> Installing python-3.11.8
-----> Installing pip, setuptools, and wheel
Collecting pip ...
-----> Installing dependencies with pip
Collecting Django==4.2.7
Collecting gunicorn==21.2.0
...
-----> Discovering process types
Procfile declares types -> web, release
-----> Compressing...
-----> Launching...
       Release phase
       web.1: up 2023/01/15 10:30:45 +0000 (~/logs)
```
- Build starts on Heroku servers
- Python and dependencies installed
- App is launched
- Migration command runs automatically
- ⏱️ **Time**: 3-8 minutes

**Possible issues:**
- ❌ "push rejected - failed to compile" → Check `git log` output for specific error
- ❌ "Procfile missing" → Verify file is in root directory

---

### Step 7: Create Admin User
```bash
heroku run python manage.py createsuperuser -a your-app-name
```
**What to expect:**
```
Running python manage.py createsuperuser on ⣾ one-off dyno... up, run.1234
Username: admin
Email address: admin@example.com
Password: 
Password (again): 
Superuser created successfully.
```
- Interactive prompts for username, email, password
- ⏱️ **Time**: 15 seconds

---

### Step 8: Test Your App
```bash
heroku open -a your-app-name
```
**What to expect:**
- Browser opens to `https://your-app-name.herokuapp.com`
- **Landing page loads** with dark theme
- **Navigation works** (links don't 404)
- **Forms are visible** and ready for input
- **Admin panel accessible** at `/admin/` with your credentials
- ⏱️ **Time**: 5-10 seconds for initial load

---

## Live Deployment Timeline

| Phase | Duration | What's Happening |
|-------|----------|-----------------|
| Login to Heroku | 30s | SSH authentication |
| Create app | 10s | Heroku infrastructure provisioned |
| Set config | 5s | Environment variables stored |
| Create database | 30-60s | PostgreSQL instance spun up |
| Push code | 3-8 min | Python buildpack, dependencies installed |
| Auto-migration | 1-2 min | Database tables created |
| **TOTAL** | **~15-20 min** | Your app is live! |

---

## Monitoring Deployment Progress

### While Code is Pushing
```bash
# In another terminal, watch for activity
heroku logs -f -a your-app-name
```
**You'll see:**
```
2024-01-15T10:30:45.000000+00:00 heroku[slug-compiler]: Slug compilation started
2024-01-15T10:31:02.000000+00:00 heroku[slug-compiler]: Python app detected
2024-01-15T10:31:15.000000+00:00 app[api]: Release process started by user
2024-01-15T10:32:30.000000+00:00 heroku[web.1]: Starting process with command `gunicorn predicting_employees_under_stress.wsgi`
2024-01-15T10:32:35.000000+00:00 app[web.1]: * Running on https://... (Press CTRL+C to quit)
```

### After Deployment
```bash
# Check if app is running
heroku ps -a your-app-name
# Output should show: web.1   up   2m
```

---

## First Load - What You'll See

### Landing Page
- ✅ Dark theme gradient (teal to orange)
- ✅ Navigation bar with links
- ✅ Hero section with login/signup buttons
- ✅ Features section
- ✅ Footer with links

### Admin Panel (`/admin/`)
- ✅ Login prompt (use credentials from Step 7)
- ✅ Database records if any exist
- ✅ User management interface

### Prediction Form (`/prediction/`)
- ✅ Form for employee stress prediction
- ✅ Submit button functional
- ✅ Results displayed after submission

---

## Performance Expectations

### First Request
- **Landing page**: 2-3 seconds (cold start)
- **Admin login**: 1-2 seconds
- **Prediction request**: 1-2 seconds
- **Model loaded**: Only happens once at startup

### Subsequent Requests
- **Most requests**: < 500ms
- **Predictions**: 50-100ms (cached model)
- **Analytics queries**: < 200ms (database aggregation)

---

## Success Indicators

**You'll know deployment succeeded when:**

✅ No red errors in `heroku logs`
✅ `heroku ps` shows `web.1` with status "up"
✅ App opens in browser at `https://your-app-name.herokuapp.com`
✅ Landing page displays with dark theme
✅ Admin login works with created credentials
✅ Prediction form accepts input and returns results

---

## Common First-Time Questions

### Q: "My app shows error 500, is it broken?"
A: Check logs with `heroku logs -a app-name` (last 50 lines shown). Usually a quick fix based on error message. See DEPLOYMENT_TROUBLESHOOTING.md.

### Q: "When I refresh, will I lose my data?"
A: No! Heroku restarts the dyno (web server) but PostgreSQL database persists. Data is safe.

### Q: "Can I train the model on Heroku?"
A: Yes, but requires scheduling. Run: `heroku run python train_xgboost_model.py -a app-name` (will take 2-5 min).

### Q: "How do I update my app after deployment?"
A: Make code changes locally, commit, then: `git push heroku main`

### Q: "I see a white screen or blank page"
A: Usually static files issue. Run: `heroku run python manage.py collectstatic -a app-name`

### Q: "Can I use a custom domain?"
A: Yes! Contact Heroku support or add domain in app settings console.

---

## Next Steps After Deployment

1. **Create Admin User** (if not done): `heroku run python manage.py createsuperuser -a your-app-name`

2. **Add Employee Records**: 
   - Login to `/admin/`
   - Add employees manually or via bulk import

3. **Train ML Model** (optional but recommended):
   ```bash
   heroku run python train_xgboost_model.py -a your-app-name
   ```

4. **Monitor App**:
   ```bash
   heroku logs -t -a your-app-name  # Real-time logs
   heroku ps -a your-app-name       # Process status
   heroku config -a your-app-name   # View configs
   ```

5. **Share Your App**:
   - Share the URL: `https://your-app-name.herokuapp.com`
   - Create accounts for users
   - Train them on using the prediction form

---

## Estimated Timeline

- ⏱️ **Prerequisites check**: 5 min
- ⏱️ **Account + CLI setup**: 10 min
- ⏱️ **Git initialization**: 2 min
- ⏱️ **Deployment process**: 15-20 min
- ⏱️ **Verification + testing**: 5 min
- **🎉 TOTAL**: ~40-45 min to live app

---

**Questions?** Check DEPLOYMENT_TROUBLESHOOTING.md or see the logs: `heroku logs -a your-app-name`

**Ready to deploy?** Run: `python heroku_deploy.py` (interactive guide) or follow QUICK_DEPLOY.md (command-by-command)
