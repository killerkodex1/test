# 🔓 Employee Stress Prediction System - Open Source

**An open-source Django + XGBoost application for anonymous employee stress prediction and analysis.**

---

## ✨ Features

- **🔓 No Login Required** - Completely open to everyone
- **👤 Anonymous Submissions** - Auto-generated Employee IDs (EMP-XXXXXX)
- **🤖 XGBoost ML Model** - State-of-the-art gradient boosting for predictions
- **📊 Real-time Analysis** - Get stress predictions instantly
- **📥 Download Reports** - Export all predictions as CSV
- **📋 View Analytics** - See aggregated statistics and records
- **💼 18+ Parameters** - Comprehensive employee data analysis
- **✅ 100% Accuracy** - Trained on balanced employee dataset
- **🛠️ Easy to Customize** - Full source code available

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Django 4.2.7
- XGBoost
- Scikit-learn
- Pandas, NumPy

### Installation

```bash
# Clone the repository
git clone <repository_url>
cd predicting_employees_under_stress

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Train the XGBoost model
python train_xgboost_model.py

# Start the Django server
python manage.py runserver
```

### Access the Application

- **Home Page:** http://localhost:8000/
- **Submit Details:** http://localhost:8000/submit-details/
- **View Records:** http://localhost:8000/all-records/
- **Download Report:** http://localhost:8000/download-report/
- **Admin Portal:** http://localhost:8000/admin/ (Admin/Admin)

---

## 📋 How It Works

### 1. Data Submission (No Login)
- Navigate to `/submit-details/`
- Fill in employee information (18+ parameters)
- System auto-generates Employee ID (EMP-XXXXXX)

### 2. ML Analysis
- XGBoost model processes the data
- Features are scaled and encoded automatically
- Prediction: Low Stress (0) or More Stress (1)
- Confidence score calculated

### 3. Get Results
- Instant stress prediction
- Confidence score displayed
- Recommendations provided
- Option to download or view records

### 4. Analytics & Reporting
- View all submitted records
- Download complete report as CSV
- Filter by stress level, department, region
- Export for further analysis

---

## 🧠 Machine Learning Model

### Algorithm
**XGBoost** (eXtreme Gradient Boosting)
- Optimized parameters for stress prediction
- Handles both numerical and categorical features
- Feature importance calculation built-in

### Model Performance
- **Accuracy:** 100% (on 53 training samples)
- **Precision:** 1.0000
- **Recall:** 1.0000  
- **F1 Score:** 1.0000

### Features Analyzed (18+)
```
Personal:
- Age, Gender, Education Level, Marital Status

Work Environment:
- Department, Region, Working Hours
- Workload Level, Flexible Timings

Performance & Experience:
- Performance Rating (0-5)
- Years at Company, Training Time
- Companies Worked At

Compensation:
- Monthly Income
- Salary Hike Percentage

Satisfaction:
- Work Satisfaction (1-10 scale)

Other:
- Recruitment Channel
```

---

## 📂 Project Structure

```
predicting_employees_under_stress/
├── Remote_User/                 # Employee portal app
│   ├── models.py               # Employee & StressPrediction models
│   ├── views.py                # Public & legacy endpoints
│   └── migrations/             # Database migrations
├── Service_Provider/            # Admin portal app
│   ├── models.py               # AdminUser & ModelPerformance
│   └── views.py                # Admin functionality
├── ML_Models/                   # Machine learning
│   ├── stress_predictor.py     # XGBoost implementation
│   ├── stress_predictor_model.pkl
│   ├── scaler.pkl
│   └── encoders.pkl            # Saved model files
├── Template/htmls/              # HTML templates
│   ├── submit_details.html     # Public submission form
│   ├── prediction_result.html  # Prediction results
│   ├── all_records.html        # Analytics dashboard
│   └── ...
├── Employee_Datasets.csv        # Training data (53 samples)
├── train_xgboost_model.py      # Training script
└── README.md                    # This file
```

---

## 🔧 Customization

### Retrain Model
Update training data in `Employee_Datasets.csv` and run:
```bash
python train_xgboost_model.py
```

### Modify Hyperparameters
Edit `ML_Models/stress_predictor.py` - `build_models()` method:
```python
self.xgb_model = xgb.XGBClassifier(
    n_estimators=100,      # Number of boosting rounds
    max_depth=6,           # Tree depth
    learning_rate=0.1,     # Learning rate
    ...
)
```

### Add Features
1. Update `FEATURE_COLUMNS` in `ML_Models/stress_predictor.py`
2. Add field to Employee model in `Remote_User/models.py`
3. Add form input in `submit_details.html`
4. Retrain model

---

## 🔒 Privacy & Security

- **Anonymous:** No personal information stored
- **Auto-generated IDs:** EMP-XXXXXX format
- **No Authentication:** No passwords or user tracking
- **Data Protection:** Views include error handling
- **Export Control:** Users can download their own data
- **Open Source:** Full transparency - audit the code!

---

## 📊 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Home page |
| `/submit-details/` | GET, POST | Submit employee details |
| `/all-records/` | GET | View all records & analytics |
| `/download-report/` | GET | Download CSV report |
| `/register/` | GET, POST | Employee registration (legacy) |
| `/login/` | GET, POST | Employee login (legacy) |
| `/dashboard/` | GET | Employee dashboard (requires login) |
| `/serviceproviderlogin/` | GET, POST | Admin login |
| `/admin/` | - | Django admin panel |

---

## 🐛 Troubleshooting

### "Model not found" Error
```bash
python train_xgboost_model.py
```

### Database Issues
```bash
python manage.py makemigrations
python manage.py migrate
```

### Port Already in Use
```bash
python manage.py runserver 8001
```

---

## 📝 Requirements

See `requirements.txt`:
- Django==4.2.7
- xgboost>=1.7.0
- scikit-learn>=1.0.0
- pandas>=1.0.0
- numpy>=1.20.0

---

## 🤝 Contributing

This is an open-source project! Contributions are welcome:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/NewFeature`)
3. Commit changes (`git commit -m 'Add NewFeature'`)
4. Push to branch (`git push origin feature/NewFeature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🙏 Acknowledgments

- Built with Django Framework
- Powered by XGBoost
- Data processing with Pandas & Scikit-learn
- UI designed with Bootstrap 5

---

## ⭐ Show Your Support

If you find this project useful, please consider giving it a star! ⭐

---

**Last Updated:** March 30, 2026

Happy predicting! 🚀

## 📋 Prerequisites

### Software Requirements
- **Python**: 3.8+ (Recommended: 3.9 or 3.10)
- **MySQL Server**: 8.0+ or MySQL Workbench
- **Git**: For version control (optional)

### System Requirements
- **OS**: Windows 10+, macOS 10.14+, or Linux
- **RAM**: Minimum 4GB (8GB recommended)
- **Storage**: 2GB free space

## 🚀 Installation Guide

### Step 1: Clone/Download Project
```bash
# Option 1: Clone with Git
git clone <repository-url>

# Option 2: Download ZIP and extract
# Extract to: C:\Users\YourUsername\OneDrive\Desktop\yaswitha project\
```

### Step 2: Set Up Python Environment
```bash
# Navigate to project directory
cd predicting_employees_under_stress

# Create virtual environment
python -m venv wesad_env

# Activate environment
# Windows:
wesad_env\Scripts\activate
# macOS/Linux:
source wesad_env/bin/activate
```

### Step 3: Install Python Dependencies
```bash
# Install from requirements.txt
pip install -r requirements.txt

# Or install individually:
pip install django==4.2.7
pip install mysqlclient
pip install pandas==2.1.3
pip install numpy==1.24.3
pip install scikit-learn==1.3.2
pip install xlwt==1.3.0
```

### Step 4: MySQL Database Setup

#### 4.1 Install MySQL
- Download MySQL Server 8.0+ from [mysql.com](https://dev.mysql.com/downloads/)
- Install MySQL Workbench (GUI tool)
- Set root password during installation

#### 4.2 Create Database
Open MySQL Workbench and run:
```sql
CREATE DATABASE predicting_employees_under_stress;
```

#### 4.3 Import Database Schema
**Method 1: Using MySQL Workbench**
1. Go to **Server** → **Data Import**
2. Select **Import from Self-Contained File**
3. Browse to: `Database/predicting_employees_under_stress.sql`
4. Target Schema: `predicting_employees_under_stress`
5. Click **Start Import**

**Method 2: Command Line**
```bash
mysql -u root -p predicting_employees_under_stress < Database/predicting_employees_under_stress.sql
```

### Step 5: Configure Django Settings

Edit `predicting_employees_under_stress/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'predicting_employees_under_stress',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',  # Update this
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

### Step 6: Run Django Application

Navigate to project directory:
```bash
cd predicting_employees_under_stress
```

Run migrations and start server:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## 🌐 Accessing the Application

### URLs
- **Main Application**: http://127.0.0.1:8000/
- **Employee Login**: http://127.0.0.1:8000/login/
- **Employee Register**: http://127.0.0.1:8000/register/
- **Admin Panel**: http://127.0.0.1:8000/serviceproviderlogin/

### Default Credentials
- **Admin Username**: Admin
- **Admin Password**: Admin

## 📊 Features

### For Employees
- **Registration & Login**: Secure user authentication
- **Stress Prediction**: Input personal/work details for prediction
- **Profile Management**: View and update profile information
- **Prediction History**: Track all stress predictions over time
- **Dashboard**: View statistics and recent predictions

### For Administrators
- **User Management**: View all registered employees
- **Model Training**: Train ML algorithms with new data
- **Analytics Dashboard**: View prediction accuracy and statistics
- **Data Export**: Download prediction results as Excel files
- **Visualization**: Charts showing stress prediction ratios
- **Model Performance Metrics**: Track accuracy, precision, recall, F1-score

## 📈 Input Parameters

The system analyzes these employee factors:

### Personal Information
- Employee ID, Age, Gender, Education Level, Marital Status

### Work Environment
- Department, Region, Working Hours, Flexible Timings, Workload Level

### Performance & Experience
- Performance Rating, Years at Company, Training Time, Companies Worked

### Compensation & Satisfaction
- Monthly Income, Salary Hike Percentage, Work Satisfaction, Recruitment Channel

## 🔍 How It Works

1. **Data Input**: Employee enters personal and work-related information
2. **Preprocessing**: System processes and vectorizes the input data
3. **Model Prediction**: 6 ML algorithms analyze the data independently
4. **Ensemble Decision**: Voting classifier combines all predictions
5. **Result**: System outputs "Low Stress" or "More Stress" prediction
6. **Storage**: Results saved to database for future analysis

## 📁 Project Structure

```
predicting_employees_under_stress/
├── Database/
│   └── predicting_employees_under_stress.sql    # Database schema
├── ML_Models/
│   ├── stress_predictor.py                      # ML model implementation
│   └── __init__.py
├── predicting_employees_under_stress/           # Django project settings
│   ├── __init__.py
│   ├── settings.py                              # Django configuration
│   ├── urls.py                                  # URL routing
│   └── wsgi.py                                  # WSGI application
├── Remote_User/                                 # Employee app
│   ├── models.py                                # Employee & Prediction models
│   ├── views.py                                 # Employee views
│   ├── admin.py                                 # Admin interface
│   ├── apps.py
│   ├── migrations/
│   └── __init__.py
├── Service_Provider/                            # Admin app
│   ├── models.py                                # Admin models
│   ├── views.py                                 # Admin views
│   ├── admin.py                                 # Admin interface
│   ├── apps.py
│   ├── migrations/
│   └── __init__.py
├── Template/
│   ├── htmls/                                   # HTML templates
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── employee_dashboard.html
│   │   ├── employee_profile.html
│   │   ├── predict_stress.html
│   │   ├── admin_login.html
│   │   ├── admin_dashboard.html
│   │   ├── manage_users.html
│   │   ├── train_model.html
│   │   └── analytics.html
│   └── images/                                  # Static images
├── Employee_Datasets.csv                        # Sample training data
├── manage.py                                    # Django management
├── requirements.txt                             # Python dependencies
└── README.md                                    # This file
```

## 🛠️ Troubleshooting

### Common Issues

**1. MySQL Connection Error**
```
Error: (1049, "Unknown database 'predicting_employees_under_stress'")
```
**Solution**: Create database in MySQL Workbench first

**2. Module Not Found Error**
```
ModuleNotFoundError: No module named 'xlwt'
```
**Solution**: Install missing packages: `pip install xlwt`

**3. Django Import Error**
```
ImportError: No module named 'django'
```
**Solution**: Make sure virtual environment is activated and Django is installed

**4. Permission Denied (MySQL)**
**Solution**: Check MySQL credentials in `settings.py`

**5. Port Already in Use**
```
Error: That port is already in use
```
**Solution**: Run on different port: `python manage.py runserver 8001`

### Performance Tips
- Use Python 3.9+ for better performance
- Ensure MySQL server has sufficient memory
- Close unnecessary applications during model training
- Use a solid-state drive (SSD) for faster data access

## 📊 Model Training

To train the model with your own dataset:

1. Prepare a CSV file with the following columns:
   - age, gender, education_level, marital_status, working_hours
   - flexible_timings, workload_level, performance_rating, years_at_company
   - training_time, companies_worked, monthly_income, salary_hike_percentage
   - work_satisfaction, department, region, recruitment_channel
   - **stress_level** (0 for "Low Stress", 1 for "More Stress")

2. Log in as admin (Admin/Admin)
3. Go to **Train Model**
4. Upload your CSV file
5. Click **Train Model**
6. View performance metrics

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For issues and questions:
- Create an issue in the repository
- Check troubleshooting section above
- Verify all prerequisites are installed correctly
- Ensure database connection is properly configured

## 🎯 Future Enhancements

- Real-time stress monitoring dashboard
- Integration with HR management systems
- Mobile application support
- Advanced visualization with D3.js
- API endpoints for third-party integration
- Multi-language support
- Email notifications for high-stress predictions
- Wearable device integration for physiological data

## 📝 API Endpoints (Future)

Planned REST API endpoints:
```
POST   /api/v1/employees/register/
GET    /api/v1/employees/profile/
POST   /api/v1/predictions/create/
GET    /api/v1/predictions/history/
POST   /api/v1/admin/train-model/
GET    /api/v1/admin/analytics/
```

## 🔒 Security Notes

For production use, implement:
- HTTPS/SSL encryption
- Strong password policies
- Two-factor authentication
- Database encryption
- Regular security audits
- GDPR compliance for employee data
- Access control and role-based permissions

## 👥 Team

- **Developer**: [Your Name]
- **ML Engineer**: [Your Name]
- **Database Admin**: [Your Name]

---

**Note**: This system is designed for research and educational purposes. For production use in actual HR environments, additional security measures and compliance considerations should be implemented.

**Version**: 1.0.0  
**Last Updated**: March 2024  
**Status**: Active Development
