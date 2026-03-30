from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Avg, Count, Q
from django.http import HttpResponse, JsonResponse
from .models import AdminUser, ModelPerformance
from Remote_User.models import Employee, StressPrediction
import sys
import os
from django.conf import settings

sys.path.insert(0, settings.BASE_DIR)
try:
    from ML_Models.stress_predictor import StressPredictor, train_from_csv
except ImportError:
    StressPredictor = None
    train_from_csv = None

import pandas as pd
import xlwt
from datetime import datetime
from io import BytesIO
import csv

# Admin session key
ADMIN_SESSION_KEY = 'admin_authenticated'


@require_http_methods(["GET", "POST"])
def service_provider_login(request):
    """Admin login view"""
    if request.session.get(ADMIN_SESSION_KEY):
        return redirect('admin_dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Default admin credentials
        if username == 'Admin' and password == 'Admin':
            request.session[ADMIN_SESSION_KEY] = True
            messages.success(request, 'Admin login successful!')
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid admin credentials!')
    
    return render(request, 'admin_login.html')


def admin_dashboard(request):
    """Admin dashboard view"""
    if not request.session.get(ADMIN_SESSION_KEY):
        return redirect('service_provider_login')
    
    # Get statistics
    total_employees = Employee.objects.count()
    total_predictions = StressPrediction.objects.count()
    
    # Stress level distribution
    low_stress_count = StressPrediction.objects.filter(predicted_stress='Low Stress').count()
    more_stress_count = StressPrediction.objects.filter(predicted_stress='More Stress').count()
    
    # Categorize by confidence score for risk levels
    # High Risk: confidence > 0.75, More Stress prediction
    # Medium Risk: confidence 0.5-0.75, More Stress prediction
    # Low Risk: confidence < 0.5 or Low Stress prediction
    high_risk_count = StressPrediction.objects.filter(
        Q(predicted_stress='More Stress') & Q(confidence_score__gt=0.75)
    ).count()
    medium_risk_count = StressPrediction.objects.filter(
        Q(predicted_stress='More Stress') & Q(confidence_score__lte=0.75) & Q(confidence_score__gte=0.5)
    ).count()
    low_risk_count = StressPrediction.objects.filter(
        Q(predicted_stress='Low Stress') | Q(confidence_score__lt=0.5)
    ).count()
    
    # Calculate percentages
    low_stress_percentage = (low_stress_count / total_predictions * 100) if total_predictions > 0 else 0
    more_stress_percentage = (more_stress_count / total_predictions * 100) if total_predictions > 0 else 0
    
    # Average confidence
    avg_confidence = StressPrediction.objects.aggregate(avg_conf=Avg('confidence_score'))['avg_conf'] or 0
    
    # Recent predictions
    recent_predictions = StressPrediction.objects.select_related('employee').order_by('-created_at')[:10]
    
    # Model performance
    model_perf = ModelPerformance.objects.order_by('-training_date').first()
    
    # Department-wise analytics
    department_analytics = []
    departments = Employee.objects.values_list('department', flat=True).distinct()
    for dept in departments:
        dept_predictions = StressPrediction.objects.filter(
            employee__department=dept
        )
        dept_total = dept_predictions.count()
        if dept_total > 0:
            dept_high_risk = dept_predictions.filter(
                Q(predicted_stress='More Stress') & Q(confidence_score__gt=0.75)
            ).count()
            dept_medium_risk = dept_predictions.filter(
                Q(predicted_stress='More Stress') & Q(confidence_score__lte=0.75) & Q(confidence_score__gte=0.5)
            ).count()
            dept_low_risk = dept_predictions.filter(
                Q(predicted_stress='Low Stress') | Q(confidence_score__lt=0.5)
            ).count()
            
            dept_risk_percentage = ((dept_high_risk + dept_medium_risk) / dept_total * 100) if dept_total > 0 else 0
            
            department_analytics.append({
                'name': dept,
                'total': dept_total,
                'high_risk': dept_high_risk,
                'medium_risk': dept_medium_risk,
                'low_risk': dept_low_risk,
                'risk_percentage': round(dept_risk_percentage, 1)
            })
    
    context = {
        'total_employees': total_employees,
        'total_predictions': total_predictions,
        'low_stress_count': low_stress_count,
        'more_stress_count': more_stress_count,
        'low_stress_percentage': low_stress_percentage,
        'more_stress_percentage': more_stress_percentage,
        'avg_confidence': avg_confidence,
        'recent_predictions': recent_predictions,
        'model_performance': model_perf,
        'high_risk_count': high_risk_count,
        'medium_risk_count': medium_risk_count,
        'low_risk_count': low_risk_count,
        'department_analytics': department_analytics,
    }
    
    return render(request, 'admin_dashboard.html', context)


def manage_users(request):
    """Manage users view"""
    if not request.session.get(ADMIN_SESSION_KEY):
        return redirect('service_provider_login')
    
    employees = Employee.objects.select_related('user').all()
    
    if request.method == 'POST':
        action = request.POST.get('action')
        employee_id = request.POST.get('employee_id')
        
        if action == 'delete':
            try:
                employee = Employee.objects.get(id=employee_id)
                user = employee.user
                employee.delete()
                user.delete()
                messages.success(request, 'Employee deleted successfully!')
            except Employee.DoesNotExist:
                messages.error(request, 'Employee not found!')
        
        return redirect('manage_users')
    
    context = {'employees': employees}
    return render(request, 'manage_users.html', context)


def train_model(request):
    """Train ML model view"""
    if not request.session.get(ADMIN_SESSION_KEY):
        return redirect('service_provider_login')
    
    if request.method == 'POST':
        try:
            if not train_from_csv:
                messages.error(request, 'ML models module not available. Please check installation.')
                return render(request, 'train_model.html')
            
            csv_file = request.FILES.get('csv_file')
            
            if not csv_file:
                messages.error(request, 'Please select a CSV file!')
                return render(request, 'train_model.html')
            
            # Save uploaded file temporarily
            csv_path = os.path.join(settings.BASE_DIR, 'temp_dataset.csv')
            with open(csv_path, 'wb+') as destination:
                for chunk in csv_file.chunks():
                    destination.write(chunk)
            
            # Train the model
            predictor, metrics = train_from_csv(csv_path, os.path.join(settings.BASE_DIR, 'ML_Models'))
            
            # Save metrics to database
            perf = ModelPerformance.objects.create(
                model_name='Voting Classifier Ensemble',
                accuracy=metrics['accuracy'],
                precision=metrics['precision'],
                recall=metrics['recall'],
                f1_score=metrics['f1_score'],
                training_samples=len(pd.read_csv(csv_path))
            )
            
            # Clean up temp file
            os.remove(csv_path)
            
            messages.success(request, f'Model trained successfully! Accuracy: {metrics["accuracy"]:.2%}')
            return render(request, 'train_model.html', {'metrics': metrics})
        
        except Exception as e:
            messages.error(request, f'Error training model: {str(e)}')
    
    return render(request, 'train_model.html')


def analytics(request):
    """Analytics dashboard view - Optimized with aggregation"""
    if not request.session.get(ADMIN_SESSION_KEY):
        return redirect('service_provider_login')
    
    # Get statistics with optimized database queries
    total_predictions = StressPrediction.objects.count()
    low_stress = StressPrediction.objects.filter(predicted_stress='Low Stress').count()
    more_stress = StressPrediction.objects.filter(predicted_stress='More Stress').count()
    
    # Calculate average confidence using database aggregation (not Python loop)
    avg_result = StressPrediction.objects.aggregate(avg_conf=Avg('confidence_score'))
    avg_confidence = avg_result['avg_conf'] or 0
    
    context = {
        'total_predictions': total_predictions,
        'low_stress': low_stress,
        'more_stress': more_stress,
        'low_stress_percentage': (low_stress / total_predictions * 100) if total_predictions > 0 else 0,
        'more_stress_percentage': (more_stress / total_predictions * 100) if total_predictions > 0 else 0,
        'avg_confidence': avg_confidence,
    }
    
    return render(request, 'analytics.html', context)


def export_results(request):
    """Export prediction results as Excel"""
    if not request.session.get(ADMIN_SESSION_KEY):
        return redirect('service_provider_login')
    
    try:
        # Create Excel workbook
        workbook = xlwt.Workbook()
        worksheet = workbook.add_sheet('Predictions')
        
        # Define styles
        header_style = xlwt.XFStyle()
        header_style.font.bold = True
        header_style.pattern.fill_foreground = 22  # Light blue
        header_style.pattern.pattern = xlwt.Style.pattern.SOLID_PATTERN
        
        # Write headers
        headers = ['Employee ID', 'Employee Name', 'Predicted Stress', 'Confidence Score', 
                  'NB', 'SVM', 'LR', 'KNN', 'DT', 'SGD', 'Created Date']
        for col, header in enumerate(headers):
            worksheet.write(0, col, header, header_style)
        
        # Write data
        predictions = StressPrediction.objects.select_related('employee').all()
        for row_idx, pred in enumerate(predictions, start=1):
            worksheet.write(row_idx, 0, pred.employee.employee_id)
            worksheet.write(row_idx, 1, pred.employee.user.get_full_name() or pred.employee.user.username)
            worksheet.write(row_idx, 2, pred.predicted_stress)
            worksheet.write(row_idx, 3, pred.confidence_score)
            worksheet.write(row_idx, 4, pred.naive_bayes_prediction or 'N/A')
            worksheet.write(row_idx, 5, pred.svm_prediction or 'N/A')
            worksheet.write(row_idx, 6, pred.logistic_regression_prediction or 'N/A')
            worksheet.write(row_idx, 7, pred.knn_prediction or 'N/A')
            worksheet.write(row_idx, 8, pred.decision_tree_prediction or 'N/A')
            worksheet.write(row_idx, 9, pred.sgd_prediction or 'N/A')
            worksheet.write(row_idx, 10, pred.created_at.strftime('%Y-%m-%d %H:%M'))
        
        # Save to response
        response = HttpResponse(content_type='application/ms-excel')
        response['Content-Disposition'] = f'attachment; filename="stress_predictions_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xls"'
        workbook.save(response)
        
        return response
    
    except Exception as e:
        messages.error(request, f'Error exporting results: {str(e)}')
        return redirect('analytics')


def export_csv_all(request):
    """Export all predictions as CSV"""
    if not request.session.get(ADMIN_SESSION_KEY):
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    try:
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="all_predictions_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Employee ID', 'Name', 'Department', 'Stress Level', 'Confidence Score', 'Date'])
        
        predictions = StressPrediction.objects.select_related('employee').all()
        for pred in predictions:
            writer.writerow([
                pred.employee.employee_id,
                pred.employee.user.get_full_name() or pred.employee.user.username,
                pred.employee.department,
                pred.predicted_stress,
                f"{pred.confidence_score:.2f}",
                pred.created_at.strftime('%Y-%m-%d %H:%M')
            ])
        
        return response
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def export_csv_high_risk(request):
    """Export high-risk employees as CSV"""
    if not request.session.get(ADMIN_SESSION_KEY):
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    try:
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="high_risk_employees_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Employee ID', 'Name', 'Department', 'Stress Level', 'Confidence Score', 'Date'])
        
        # Get high-risk predictions
        predictions = StressPrediction.objects.filter(
            Q(predicted_stress='More Stress') & Q(confidence_score__gt=0.75)
        ).select_related('employee')
        
        for pred in predictions:
            writer.writerow([
                pred.employee.employee_id,
                pred.employee.user.get_full_name() or pred.employee.user.username,
                pred.employee.department,
                pred.predicted_stress,
                f"{pred.confidence_score:.2f}",
                pred.created_at.strftime('%Y-%m-%d %H:%M')
            ])
        
        return response
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def export_analytics_report(request):
    """Export analytics report as text"""
    if not request.session.get(ADMIN_SESSION_KEY):
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    try:
        response = HttpResponse(content_type='text/plain')
        response['Content-Disposition'] = f'attachment; filename="analytics_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt"'
        
        total_predictions = StressPrediction.objects.count()
        low_stress = StressPrediction.objects.filter(predicted_stress='Low Stress').count()
        more_stress = StressPrediction.objects.filter(predicted_stress='More Stress').count()
        high_risk = StressPrediction.objects.filter(
            Q(predicted_stress='More Stress') & Q(confidence_score__gt=0.75)
        ).count()
        
        report = f"""
STRESS PREDICTION ANALYTICS REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*60}

SUMMARY STATISTICS:
- Total Predictions: {total_predictions}
- Low Stress Employees: {low_stress} ({low_stress/total_predictions*100 if total_predictions > 0 else 0:.1f}%)
- High Stress Employees: {more_stress} ({more_stress/total_predictions*100 if total_predictions > 0 else 0:.1f}%)
- High Risk Count: {high_risk}

DEPARTMENT BREAKDOWN:
"""
        
        departments = Employee.objects.values_list('department', flat=True).distinct()
        for dept in departments:
            dept_preds = StressPrediction.objects.filter(employee__department=dept)
            dept_total = dept_preds.count()
            dept_high_risk = dept_preds.filter(
                Q(predicted_stress='More Stress') & Q(confidence_score__gt=0.75)
            ).count()
            report += f"\n{dept}:\n"
            report += f"  Total: {dept_total}\n"
            report += f"  High Risk: {dept_high_risk}\n"
        
        response.write(report)
        return response
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def admin_logout(request):
    """Admin logout view"""
    request.session.flush()
    messages.success(request, 'Admin logged out successfully!')
    return redirect('home')
