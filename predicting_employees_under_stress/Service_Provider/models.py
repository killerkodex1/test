from django.db import models

class AdminUser(models.Model):
    """Admin user model"""
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Admin Users"

    def __str__(self):
        return self.username


class ModelPerformance(models.Model):
    """Track model performance metrics"""
    model_name = models.CharField(max_length=100)
    accuracy = models.FloatField()
    precision = models.FloatField()
    recall = models.FloatField()
    f1_score = models.FloatField()
    training_date = models.DateTimeField(auto_now_add=True)
    training_samples = models.IntegerField()
    
    class Meta:
        verbose_name_plural = "Model Performances"
        ordering = ['-training_date']

    def __str__(self):
        return f"{self.model_name} - {self.accuracy:.2%} accuracy"
