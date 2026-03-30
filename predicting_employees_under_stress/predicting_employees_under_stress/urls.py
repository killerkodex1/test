"""
URL configuration for predicting_employees_under_stress project.
"""
from django.contrib import admin
from django.urls import path, include
from Remote_User import views as remote_user_views
from Service_Provider import views as service_provider_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', remote_user_views.home, name='home'),
    
    # Public endpoints (no login required)
    path('submit-details/', remote_user_views.submit_employee_details, name='submit_details'),
    path('download-report/', remote_user_views.download_report, name='download_report'),
    path('all-records/', remote_user_views.view_all_records, name='view_all_records'),
    
    # Legacy login-based endpoints
    path('login/', remote_user_views.employee_login, name='employee_login'),
    path('register/', remote_user_views.employee_register, name='employee_register'),
    path('dashboard/', remote_user_views.employee_dashboard, name='employee_dashboard'),
    path('predict/', remote_user_views.predict_stress, name='predict_stress'),
    path('profile/', remote_user_views.employee_profile, name='employee_profile'),
    path('logout/', remote_user_views.employee_logout, name='employee_logout'),
    
    # Admin URLs
    path('serviceproviderlogin/', service_provider_views.service_provider_login, name='service_provider_login'),
    path('admin_dashboard/', service_provider_views.admin_dashboard, name='admin_dashboard'),
    path('manage_users/', service_provider_views.manage_users, name='manage_users'),
    path('train_model/', service_provider_views.train_model, name='train_model'),
    path('analytics/', service_provider_views.analytics, name='analytics'),
    path('export_results/', service_provider_views.export_results, name='export_results'),
    path('export-csv-all/', service_provider_views.export_csv_all, name='export_csv_all'),
    path('export-csv-high-risk/', service_provider_views.export_csv_high_risk, name='export_csv_high_risk'),
    path('export-analytics-report/', service_provider_views.export_analytics_report, name='export_analytics_report'),
    path('admin_logout/', service_provider_views.admin_logout, name='admin_logout'),
]
