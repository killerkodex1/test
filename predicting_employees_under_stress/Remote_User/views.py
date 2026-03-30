from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.http import HttpResponse, JsonResponse
from django.db.models import Avg
from .models import Employee, StressPrediction
import sys
import os
from django.conf import settings
import uuid
import string
import random
import logging

sys.path.insert(0, settings.BASE_DIR)
try:
    from ML_Models.stress_predictor import StressPredictor
except ImportError:
    StressPredictor = None

import pandas as pd

# Logger for performance monitoring
logger = logging.getLogger(__name__)

# Initialize ML predictor with cached model
_predictor_cache = {'instance': None, 'model_loaded': False}

def get_predictor():
    """Get or initialize the global predictor with cached model"""
    global _predictor_cache
    
    if not StressPredictor:
        return None
    
    if _predictor_cache['instance'] is None:
        try:
            _predictor_cache['instance'] = StressPredictor(
                model_path=os.path.join(settings.BASE_DIR, 'ML_Models')
            )
            # Load model once at startup
            _predictor_cache['instance'].load_model()
            _predictor_cache['model_loaded'] = True
            logger.info("✓ ML Model loaded and cached in memory")
        except Exception as e:
            logger.warning(f"Warning: Could not load ML model: {str(e)}")
            return None
    
    return _predictor_cache['instance']

# Pre-load predictor at module import
predictor = get_predictor()


def generate_employee_id():
    """Generate random employee ID"""
    prefix = "EMP"
    random_part = ''.join(random.choices(string.digits, k=6))
    return f"{prefix}-{random_part}"


def home(request):
    """Home page view - Landing page"""
    return render(request, 'landing_page.html')


@require_http_methods(["GET", "POST"])
def employee_register(request):
    """Employee registration view"""
    if request.user.is_authenticated:
        return redirect('employee_dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        # Validation
        if password != password_confirm:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return render(request, 'register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists!')
            return render(request, 'register.html')
        
        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, 'Registration successful! Please log in.')
        return redirect('employee_login')
    
    return render(request, 'register.html')


@require_http_methods(["GET", "POST"])
def employee_login(request):
    """Employee login view"""
    if request.user.is_authenticated:
        return redirect('employee_dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('employee_dashboard')
        else:
            messages.error(request, 'Invalid username or password!')
    
    return render(request, 'login.html')


@login_required(login_url='employee_login')
def employee_dashboard(request):
    """Employee dashboard view"""
    try:
        employee = Employee.objects.get(user=request.user)
    except Employee.DoesNotExist:
        employee = None
    
    predictions = StressPrediction.objects.filter(employee=employee).order_by('-created_at')[:5] if employee else []
    
    context = {
        'employee': employee,
        'recent_predictions': predictions,
        'total_predictions': StressPrediction.objects.filter(employee=employee).count() if employee else 0,
    }
    
    return render(request, 'employee_dashboard.html', context)


@login_required(login_url='employee_login')
def employee_profile(request):
    """Employee profile view"""
    try:
        employee = Employee.objects.get(user=request.user)
    except Employee.DoesNotExist:
        employee = None
    
    if request.method == 'POST':
        if not employee:
            employee = Employee(user=request.user)
        
        # Update employee data
        employee.employee_id = request.POST.get('employee_id', f'EMP_{request.user.id}')
        employee.age = int(request.POST.get('age', 0))
        employee.gender = request.POST.get('gender', 'Male')
        employee.education_level = request.POST.get('education_level', 'Bachelor')
        employee.marital_status = request.POST.get('marital_status', 'Single')
        employee.department = request.POST.get('department', '')
        employee.region = request.POST.get('region', '')
        employee.working_hours = int(request.POST.get('working_hours', 8))
        employee.flexible_timings = request.POST.get('flexible_timings') == 'on'
        employee.workload_level = request.POST.get('workload_level', 'Medium')
        employee.performance_rating = float(request.POST.get('performance_rating', 3.0))
        employee.years_at_company = int(request.POST.get('years_at_company', 0))
        employee.training_time = int(request.POST.get('training_time', 0))
        employee.companies_worked = int(request.POST.get('companies_worked', 0))
        employee.monthly_income = int(request.POST.get('monthly_income', 0))
        employee.salary_hike_percentage = float(request.POST.get('salary_hike_percentage', 0.0))
        employee.work_satisfaction = float(request.POST.get('work_satisfaction', 5.0))
        employee.recruitment_channel = request.POST.get('recruitment_channel', '')
        
        employee.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('employee_dashboard')
    
    context = {'employee': employee}
    return render(request, 'employee_profile.html', context)


@login_required(login_url='employee_login')
def predict_stress(request):
    """Stress prediction view - Optimized for efficiency"""
    try:
        employee = Employee.objects.get(user=request.user)
    except Employee.DoesNotExist:
        messages.error(request, 'Please complete your profile first!')
        return redirect('employee_profile')
    
    if request.method == 'POST':
        try:
            if not predictor:
                messages.error(request, 'ML models not available. Please contact administrator.')
                return redirect('employee_dashboard')
            
            # Prepare data for prediction - model already loaded and cached
            data = {
                'age': [employee.age],
                'gender': [employee.gender],
                'education_level': [employee.education_level],
                'marital_status': [employee.marital_status],
                'working_hours': [employee.working_hours],
                'flexible_timings': [employee.flexible_timings],
                'workload_level': [employee.workload_level],
                'performance_rating': [employee.performance_rating],
                'years_at_company': [employee.years_at_company],
                'training_time': [employee.training_time],
                'companies_worked': [employee.companies_worked],
                'monthly_income': [employee.monthly_income],
                'salary_hike_percentage': [employee.salary_hike_percentage],
                'work_satisfaction': [employee.work_satisfaction],
                'department': [employee.department],
                'region': [employee.region],
                'recruitment_channel': [employee.recruitment_channel],
            }
            
            df = pd.DataFrame(data)
            df_processed = predictor.preprocess_data(df, fit=False)
            
            # Get predictions from cached model
            prediction = predictor.predict(df_processed)[0]
            confidence = predictor.get_confidence(df_processed)
            
            # Convert prediction to string
            pred_str = 'Low Stress' if prediction == 0 else 'More Stress'
            
            # Save prediction to database
            stress_pred = StressPrediction.objects.create(
                employee=employee,
                predicted_stress=pred_str,
                confidence_score=confidence,
                naive_bayes_prediction=pred_str,
                svm_prediction=pred_str,
                logistic_regression_prediction=pred_str,
                knn_prediction=pred_str,
                decision_tree_prediction=pred_str,
                sgd_prediction=pred_str,
            )
            
            messages.success(request, f'Prediction: {pred_str} (Confidence: {confidence:.2%})')
            return redirect('employee_dashboard')
        
        except ValueError as e:
            messages.error(request, f'Invalid input data: {str(e)}')
            logger.error(f"ValueError in predict_stress: {str(e)}")
            return redirect('employee_dashboard')
        except Exception as e:
            messages.error(request, f'Error in prediction: {str(e)}')
            logger.error(f"Unexpected error in predict_stress: {str(e)}")
            return redirect('employee_dashboard')
    
    return render(request, 'predict_stress.html', {'employee': employee})


@login_required(login_url='employee_login')
def employee_logout(request):
    """Employee logout view"""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


# ===== OPEN SOURCE PUBLIC ENDPOINTS (NO LOGIN REQUIRED) =====

@require_http_methods(["GET", "POST"])
def submit_employee_details(request):
    """Public endpoint to submit employee details and get stress prediction - Optimized"""
    if request.method == 'POST':
        try:
            # Generate unique employee ID
            emp_id = generate_employee_id()
            
            # Get form data
            data = {
                'age': [int(request.POST.get('age', 0))],
                'gender': [request.POST.get('gender', 'Male')],
                'education_level': [request.POST.get('education_level', 'Bachelor')],
                'marital_status': [request.POST.get('marital_status', 'Single')],
                'working_hours': [int(request.POST.get('working_hours', 8))],
                'flexible_timings': [int(request.POST.get('flexible_timings', 0))],
                'workload_level': [request.POST.get('workload_level', 'Medium')],
                'performance_rating': [float(request.POST.get('performance_rating', 3.5))],
                'years_at_company': [int(request.POST.get('years_at_company', 0))],
                'training_time': [int(request.POST.get('training_time', 0))],
                'companies_worked': [int(request.POST.get('companies_worked', 0))],
                'monthly_income': [int(request.POST.get('monthly_income', 0))],
                'salary_hike_percentage': [float(request.POST.get('salary_hike_percentage', 0))],
                'work_satisfaction': [float(request.POST.get('work_satisfaction', 5))],
                'department': [request.POST.get('department', 'Engineering')],
                'region': [request.POST.get('region', 'India')],
                'recruitment_channel': [request.POST.get('recruitment_channel', 'LinkedIn')],
            }
            
            # Create employee directly - no get_or_create inefficiency
            employee = Employee.objects.create(
                employee_id=emp_id,
                user=None,
                age=data['age'][0],
                gender=data['gender'][0],
                education_level=data['education_level'][0],
                marital_status=data['marital_status'][0],
                working_hours=data['working_hours'][0],
                flexible_timings=data['flexible_timings'][0],
                workload_level=data['workload_level'][0],
                performance_rating=data['performance_rating'][0],
                years_at_company=data['years_at_company'][0],
                training_time=data['training_time'][0],
                companies_worked=data['companies_worked'][0],
                monthly_income=data['monthly_income'][0],
                salary_hike_percentage=data['salary_hike_percentage'][0],
                work_satisfaction=data['work_satisfaction'][0],
                department=data['department'][0],
                region=data['region'][0],
                recruitment_channel=data['recruitment_channel'][0],
            )
            
            # Get stress prediction from cached model
            if predictor:
                df = pd.DataFrame(data)
                df_processed = predictor.preprocess_data(df, fit=False)
                
                prediction = predictor.predict(df_processed)[0]
                confidence = predictor.get_confidence(df_processed)
                
                pred_str = 'Low Stress' if prediction == 0 else 'More Stress'
                
                # Save prediction
                stress_pred = StressPrediction.objects.create(
                    employee=employee,
                    predicted_stress=pred_str,
                    confidence_score=confidence,
                    naive_bayes_prediction=pred_str,
                    svm_prediction=pred_str,
                    logistic_regression_prediction=pred_str,
                    knn_prediction=pred_str,
                    decision_tree_prediction=pred_str,
                    sgd_prediction=pred_str,
                )
                
                context = {
                    'employee_id': emp_id,
                    'prediction': pred_str,
                    'confidence': f"{confidence:.2%}",
                    'message': f'✅ Analysis Complete! Your Employee ID: {emp_id}',
                    'prediction_id': stress_pred.id
                }
                return render(request, 'prediction_result.html', context)
            else:
                messages.error(request, 'ML model not available')
                return redirect('submit_details')
        
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            return redirect('submit_details')
    
    return render(request, 'submit_details.html')


@require_http_methods(["GET"])
def download_report(request):
    """Download individual employee prediction as PDF report"""
    try:
        from datetime import datetime
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_CENTER, TA_LEFT
        
        # Get prediction ID from URL parameter
        prediction_id = request.GET.get('id')
        if not prediction_id:
            messages.error(request, 'No prediction ID provided')
            return redirect('home')
        
        # Get the specific prediction
        try:
            prediction = StressPrediction.objects.get(id=prediction_id)
            employee = prediction.employee
        except StressPrediction.DoesNotExist:
            messages.error(request, 'Prediction record not found')
            return redirect('home')
        
        # Create PDF response
        response = HttpResponse(content_type='application/pdf')
        filename = f"stress_report_{employee.employee_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        
        # Create PDF document
        doc = SimpleDocTemplate(response, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
        elements = []
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#333333'),
            spaceAfter=12,
            fontName='Helvetica-Bold'
        )
        
        # Title
        title = Paragraph("📊 Individual Stress Prediction Report", title_style)
        elements.append(title)
        
        # Report info
        elements.append(Spacer(1, 0.2*inch))
        info_text = Paragraph(
            f"<b>Report Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>" +
            f"<b>Employee ID:</b> {employee.employee_id}<br/>" +
            f"<b>Analysis Date:</b> {prediction.created_at.strftime('%Y-%m-%d %H:%M:%S')}<br/>" +
            f"<b>System:</b> Open Source Employee Stress Prediction (XGBoost)",
            styles['Normal']
        )
        elements.append(info_text)
        elements.append(Spacer(1, 0.3*inch))
        
        # Prediction Result
        pred_status = "✅ LOW STRESS" if prediction.predicted_stress == 'Low Stress' else "⚠️ HIGH STRESS"
        pred_color = colors.HexColor('#28a745') if prediction.predicted_stress == 'Low Stress' else colors.HexColor('#ffc107')
        
        result_style = ParagraphStyle(
            'ResultStyle',
            parent=styles['Heading2'],
            fontSize=18,
            textColor=pred_color,
            spaceAfter=12,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        result_text = Paragraph(pred_status, result_style)
        elements.append(result_text)
        
        confidence_text = Paragraph(
            f"<b>Confidence Score:</b> {prediction.confidence_score*100:.2f}%",
            styles['Normal']
        )
        elements.append(confidence_text)
        elements.append(Spacer(1, 0.3*inch))
        
        # Personal Information Section
        elements.append(Paragraph("Personal Information", heading_style))
        personal_data = [
            ['Age:', str(employee.age)],
            ['Gender:', employee.gender],
            ['Education Level:', employee.education_level],
            ['Marital Status:', employee.marital_status],
        ]
        personal_table = Table(personal_data, colWidths=[2*inch, 3*inch])
        personal_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f5ff')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        elements.append(personal_table)
        elements.append(Spacer(1, 0.2*inch))
        
        # Work Information Section
        elements.append(Paragraph("Work Information", heading_style))
        work_data = [
            ['Department:', employee.department],
            ['Region:', employee.region],
            ['Working Hours/Day:', str(employee.working_hours)],
            ['Workload Level:', employee.workload_level],
            ['Years at Company:', str(employee.years_at_company)],
        ]
        work_table = Table(work_data, colWidths=[2*inch, 3*inch])
        work_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f5ff')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        elements.append(work_table)
        elements.append(Spacer(1, 0.2*inch))
        
        # Performance & Compensation Section
        elements.append(Paragraph("Performance & Compensation", heading_style))
        perf_data = [
            ['Performance Rating:', f"{employee.performance_rating}/5.0"],
            ['Monthly Income:', f"${employee.monthly_income}"],
            ['Salary Hike Percentage:', f"{employee.salary_hike_percentage}%"],
            ['Work Satisfaction:', f"{employee.work_satisfaction}/10"],
            ['Training Time/Year:', f"{employee.training_time} hours"],
        ]
        perf_table = Table(perf_data, colWidths=[2*inch, 3*inch])
        perf_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f5ff')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        elements.append(perf_table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Recommendations
        elements.append(Paragraph("Recommendations", heading_style))
        if prediction.predicted_stress == 'Low Stress':
            rec_text = Paragraph(
                "✅ <b>Excellent! You are maintaining a healthy stress level.</b><br/><br/>" +
                "Recommendations:<br/>" +
                "• Continue with your current work practices<br/>" +
                "• Maintain regular breaks and exercise routines<br/>" +
                "• Keep a healthy work-life balance<br/>" +
                "• Have regular check-ins with your manager<br/>" +
                "• Share your strategies with colleagues",
                styles['Normal']
            )
        else:
            rec_text = Paragraph(
                "⚠️ <b>Alert: Elevated stress levels detected.</b><br/><br/>" +
                "Recommendations:<br/>" +
                "• Consider speaking with your HR department<br/>" +
                "• Increase work-life balance activities<br/>" +
                "• Seek support from colleagues or mentors<br/>" +
                "• Take regular breaks during your workday<br/>" +
                "• Consider professional counseling if needed<br/>" +
                "• Review your workload with your manager",
                styles['Normal']
            )
        elements.append(rec_text)
        elements.append(Spacer(1, 0.3*inch))
        
        # Footer
        footer_text = Paragraph(
            "<hr/><i>This is a confidential, automatically generated report from the Open Source Employee Stress Prediction System. " +
            "This report contains individual predictions and recommendations. Data is anonymous and for informational purposes only.</i>",
            styles['Normal']
        )
        elements.append(footer_text)
        
        # Build PDF
        doc.build(elements)
        
        return response
    except Exception as e:
        messages.error(request, f'Error generating PDF report: {str(e)}')
        return redirect('home')


@require_http_methods(["GET"])
def view_all_records(request):
    """Admin view: See all submitted employee records"""
    employees = Employee.objects.all().order_by('-created_at')
    predictions = StressPrediction.objects.all().order_by('-created_at')
    
    context = {
        'employees': employees,
        'predictions': predictions,
        'total_employees': employees.count(),
        'total_predictions': predictions.count(),
        'low_stress_count': predictions.filter(predicted_stress='Low Stress').count(),
        'high_stress_count': predictions.filter(predicted_stress='More Stress').count(),
    }
    
    return render(request, 'all_records.html', context)
