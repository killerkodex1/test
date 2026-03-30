from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    """Employee model for storing employee information"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    employee_id = models.CharField(max_length=50, unique=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=20, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')])
    education_level = models.CharField(max_length=50, choices=[
        ('High School', 'High School'),
        ('Bachelor', 'Bachelor'),
        ('Master', 'Master'),
        ('PhD', 'PhD'),
    ])
    marital_status = models.CharField(max_length=50, choices=[
        ('Single', 'Single'),
        ('Married', 'Married'),
        ('Divorced', 'Divorced'),
        ('Widowed', 'Widowed'),
    ])
    department = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    working_hours = models.IntegerField()
    flexible_timings = models.BooleanField(default=False)
    workload_level = models.CharField(max_length=50, choices=[
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ])
    performance_rating = models.FloatField()
    years_at_company = models.IntegerField()
    training_time = models.IntegerField()
    companies_worked = models.IntegerField()
    monthly_income = models.IntegerField()
    salary_hike_percentage = models.FloatField()
    work_satisfaction = models.FloatField()
    recruitment_channel = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Employees"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.employee_id} - {self.user.username}"


class StressPrediction(models.Model):
    """Model to store stress predictions"""
    STRESS_LEVELS = [
        ('Low Stress', 'Low Stress'),
        ('More Stress', 'More Stress'),
    ]
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='predictions')
    predicted_stress = models.CharField(max_length=50, choices=STRESS_LEVELS)
    confidence_score = models.FloatField()
    
    # Individual algorithm predictions
    naive_bayes_prediction = models.CharField(max_length=50, null=True, blank=True)
    svm_prediction = models.CharField(max_length=50, null=True, blank=True)
    logistic_regression_prediction = models.CharField(max_length=50, null=True, blank=True)
    knn_prediction = models.CharField(max_length=50, null=True, blank=True)
    decision_tree_prediction = models.CharField(max_length=50, null=True, blank=True)
    sgd_prediction = models.CharField(max_length=50, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Stress Predictions"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.employee.employee_id} - {self.predicted_stress} ({self.created_at.date()})"
