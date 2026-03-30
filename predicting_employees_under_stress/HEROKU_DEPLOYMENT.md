# Heroku Deployment Guide - StressPredictor

This guide will help you deploy the StressPredictor application to Heroku.

## Prerequisites

1. **Heroku Account**: Sign up at [https://www.heroku.com](https://www.heroku.com)
2. **Heroku CLI**: Download and install from [https://devcenter.heroku.com/articles/heroku-cli](https://devcenter.heroku.com/articles/heroku-cli)
3. **Git**: Already installed on your system

## Step 1: Login to Heroku

```bash
heroku login
```

This will open your browser to authenticate. Follow the prompts.

## Step 2: Create a Heroku App

```bash
heroku create your-app-name
```

Replace `your-app-name` with your desired app name (must be unique across Heroku). You can also omit the name and Heroku will generate one.

**Example:**
```bash
heroku create stresspredictor-app
```

## Step 3: Configure Environment Variables

Set the required environment variables on Heroku:

```bash
# Set Django secret key (generate a new one)
heroku config:set SECRET_KEY='your-very-secret-key-here'

# Set debug mode to False (production)
heroku config:set DEBUG='False'

# Set allowed hosts
heroku config:set ALLOWED_HOSTS='your-app-name.herokuapp.com'
```

**Important**: Generate a strong SECRET_KEY. You can use:
```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

## Step 4: Add PostgreSQL Database

Heroku provides a PostgreSQL database add-on. Add it to your app:

```bash
heroku addons:create heroku-postgresql:mini
```

Or use the free tier (limited):
```bash
heroku addons:create heroku-postgresql:hobby-dev
```

Heroku will automatically set the `DATABASE_URL` environment variable.

## Step 5: Collect Static Files

Static files are handled automatically by WhiteNoise during the build process. Just make sure everything is in the `Template` directory.

## Step 6: Deploy to Heroku

### Initialize Git Repository (if not done)
```bash
git init
git add .
git commit -m "Initial commit for Heroku deployment"
```

### Add Heroku Remote
```bash
heroku git:remote -a your-app-name
```

### Push to Heroku
```bash
git push heroku main
```

Or if using `master` branch:
```bash
git push heroku master
```

## Step 7: Run Migrations

After deployment, run database migrations:

```bash
heroku run python manage.py migrate
```

Create a superuser (optional, for admin access):
```bash
heroku run python manage.py createsuperuser
```

## Step 8: Train the ML Model (Optional)

If you want to train the model on Heroku:

```bash
heroku run python train_xgboost_model.py
```

This will train the XGBoost model using the Employee_Datasets.csv file.

## Step 9: Access Your App

Your app is now live! Access it at:
```
https://your-app-name.herokuapp.com
```

## View Application Logs

To monitor your application:

```bash
heroku logs -t
```

For more detailed error information:
```bash
heroku logs --tail
```

## Useful Heroku Commands

```bash
# View app info
heroku info

# View all environment variables
heroku config

# Update an environment variable
heroku config:set VARIABLE_NAME='value'

# Delete an environment variable
heroku config:unset VARIABLE_NAME

# Restart the app
heroku restart

# Scale web dynos (workers)
heroku ps:scale web=1

# View running processes
heroku ps

# SSH into the dyno
heroku run bash
```

## Troubleshooting

### Issue: Application crashes on startup

**Solution**: Check logs with `heroku logs -t` for detailed error messages.

### Issue: Database errors

**Solution**: Ensure migrations have run:
```bash
heroku run python manage.py migrate
```

### Issue: Static files not loading

**Solution**: Collect static files:
```bash
heroku run python manage.py collectstatic --no-input
```

### Issue: ML Model not available

**Solution**: Train the model:
```bash
heroku run python train_xgboost_model.py
```

### Issue: Out of memory

**Solution**: Upgrade to a larger dyno:
```bash
heroku ps:type web=standard-1x
```

## Pricing

**Free Tier:**
- Limited dyno hours/month
- No database persistence
- Dyno sleeps after 30 min inactivity

**Paid Tiers:**
- Eco plan: $5/month (1000 dyno hours/month)
- Basic plan: $50/month (24/7 availability)
- Standard plan: $100/month+ (upgraded servers)

## Environment Variables Reference

| Variable | Value | Description |
|----------|-------|-------------|
| `SECRET_KEY` | Generated string | Django secret key |
| `DEBUG` | `False` | Disable debug mode in production |
| `ALLOWED_HOSTS` | `app-name.herokuapp.com` | Allowed domain |
| `DATABASE_URL` | Auto-set | PostgreSQL connection string |

## Production Checklist

- [ ] SECRET_KEY is set and strong
- [ ] DEBUG is set to False
- [ ] ALLOWED_HOSTS is configured correctly
- [ ] Database migrations have run
- [ ] PostgreSQL database is provisioned
- [ ] ML model is trained (or using pre-trained model)
- [ ] Static files are collected
- [ ] Environment variables are set
- [ ] Testing on Heroku works

## Additional Resources

- [Heroku Django Documentation](https://devcenter.heroku.com/articles/deploying-python-and-django-apps-on-heroku)
- [Heroku PostgreSQL Documentation](https://devcenter.heroku.com/articles/heroku-postgresql)
- [Procfile Reference](https://devcenter.heroku.com/articles/procfile)

## Support

For issues or questions, refer to:
1. Heroku Logs: `heroku logs -t`
2. Heroku Status Page: https://status.heroku.com
3. Django Documentation: https://docs.djangoproject.com
