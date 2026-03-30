from django.contrib import admin
from .models import Employee, StressPrediction

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('employee_id', 'user', 'department', 'region', 'created_at')
    search_fields = ('employee_id', 'user__username')
    list_filter = ('department', 'gender', 'created_at')


@admin.register(StressPrediction)
class StressPredictionAdmin(admin.ModelAdmin):
    list_display = ('employee', 'predicted_stress', 'confidence_score', 'created_at')
    search_fields = ('employee__employee_id',)
    list_filter = ('predicted_stress', 'created_at')
