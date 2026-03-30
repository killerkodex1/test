# Quick Start Guide - Employee Stress Prediction System

## ⚡ 5-Minute Setup

Follow these steps to get the application running:

### 1. Prerequisites Check
- [ ] Python 3.8+ installed: `python --version`
- [ ] MySQL 8.0+ installed: Check MySQL Workbench
- [ ] Project downloaded/cloned

### 2. Virtual Environment Setup (2 minutes)
```bash
# Open Command Prompt in project directory
cd predicting_employees_under_stress

# Create virtual environment
python -m venv wesad_env

# Activate it
wesad_env\Scripts\activate

# You should see (wesad_env) in your terminal
```

### 3. Install Dependencies (2 minutes)
```bash
pip install -r requirements.txt

# Wait for installation to complete
```

### 4. Database Setup (1 minute)
```bash
# Option A: Using MySQL Workbench
1. Open MySQL Workbench
2. Go to Server → Data Import
3. Select Database/predicting_employees_under_stress.sql
4. Click Start Import

# Option B: Command Line
mysql -u root -p < Database/predicting_employees_under_stress.sql
# When prompted, enter your MySQL password
```

### 5. Configure Settings (15 seconds)
Edit `predicting_employees_under_stress/settings.py`:
```python
DATABASES = {
    'default': {
        'PASSWORD': 'your_mysql_password',  # Change 'root' if different
    }
}
```

### 6. Run Django (10 seconds)
```bash
python manage.py migrate
python manage.py runserver
```

### 7. Access Application
- **Homepage**: http://127.0.0.1:8000/
- **Employee Login**: http://127.0.0.1:8000/login/
- **Admin Login**: http://127.0.0.1:8000/serviceproviderlogin/
- **Test Credentials**: Admin / Admin

---

## 📋 First-Time User Workflow

### As an Employee:
1. Click **Register** on homepage
2. Create account (username, email, password)
3. Log in
4. Go to **Profile** and fill all information
5. Click **Get Prediction** to see stress level
6. View results on **Dashboard**

### As an Admin:
1. Click **Admin** on homepage
2. Login with: **Admin** / **Admin**
3. View dashboard statistics
4. Go to **Manage Users** to see employees
5. Go to **Train Model** to upload Employee_Datasets.csv
6. Check **Analytics** for predictions
7. **Export Results** to Excel

---

## 🆘 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "Module not found" | Activate venv: `wesad_env\Scripts\activate` |
| "Unknown database" | Import SQL schema first |
| "Connection refused" | Check MySQL is running |
| "Port 8000 in use" | Run: `python manage.py runserver 8001` |
| Import error in views | Check all apps in INSTALLED_APPS in settings.py |

---

## 📊 Test with Sample Data

1. Log in as Admin
2. Go to **Train Model**
3. Upload: `Employee_Datasets.csv`
4. Click **Train Model**
5. View accuracy metrics
6. See predictions immediately become available

---

## 🎯 Next Steps

After installation:
- [ ] Test registration/login flow
- [ ] Create test employee profile
- [ ] Get a stress prediction
- [ ] Train model with sample data
- [ ] Review analytics dashboard
- [ ] Export results to Excel

---

## 📞 Need Help?

1. Check README.md for detailed documentation
2. Review troubleshooting section
3. Verify all prerequisites installed
4. Check Django logs for errors

---

**Enjoy using the Employee Stress Prediction System!** 🎉
