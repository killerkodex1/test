from django.contrib import admin
from .models import AdminUser, ModelPerformance

@admin.register(AdminUser)
class AdminUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'created_at')
    search_fields = ('username', 'email')


@admin.register(ModelPerformance)
class ModelPerformanceAdmin(admin.ModelAdmin):
    list_display = ('model_name', 'accuracy', 'precision', 'recall', 'f1_score', 'training_date')
    search_fields = ('model_name',)
    list_filter = ('training_date',)
