"""
XGBoost Model Training Script
Trains and saves XGBoost model for stress prediction
"""

import sys
import os
import pandas as pd
from pathlib import Path

# Add the project directory to the path
sys.path.insert(0, str(Path(__file__).parent))

from ML_Models.stress_predictor import StressPredictor

def train_xgboost_model():
    """Train XGBoost model with optimal hyperparameters"""
    
    print("📚 Loading Employee Dataset...")
    csv_path = os.path.join(os.path.dirname(__file__), 'Employee_Datasets.csv')
    
    # Read the CSV
    df = pd.read_csv(csv_path)
    print(f"✓ Loaded {len(df)} employee records")
    
    # Prepare features and target
    FEATURE_COLUMNS = [
        'age', 'gender', 'education_level', 'marital_status',
        'working_hours', 'flexible_timings', 'workload_level',
        'performance_rating', 'years_at_company', 'training_time',
        'companies_worked', 'monthly_income', 'salary_hike_percentage',
        'work_satisfaction', 'department', 'region', 'recruitment_channel'
    ]
    
    X = df[FEATURE_COLUMNS]
    y = df['stress_level']
    
    print("\n🤖 Training XGBoost model...")
    
    # Create predictor
    predictor = StressPredictor(model_path=os.path.join(os.path.dirname(__file__), 'ML_Models'))
    
    # Preprocess data
    X_processed = predictor.preprocess_data(X, fit=True)
    
    # Train model
    predictor.train(X_processed, y)
    
    # Evaluate on same data (for reference)
    y_pred = predictor.predict(X_processed)
    
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
    
    accuracy = accuracy_score(y, y_pred)
    precision = precision_score(y, y_pred, average='weighted', zero_division=0)
    recall = recall_score(y, y_pred, average='weighted', zero_division=0)
    f1 = f1_score(y, y_pred, average='weighted', zero_division=0)
    
    print(f"\n✅ Model Training Complete!")
    print(f"   Accuracy:  {accuracy:.4f} ({accuracy*100:.2f}%)")
    print(f"   Precision: {precision:.4f}")
    print(f"   Recall:    {recall:.4f}")
    print(f"   F1 Score:  {f1:.4f}")
    
    # Save model
    predictor.save_model()
    print(f"\n💾 Pretrained XGBoost model saved to ML_Models/")
    print(f"   ✓ stress_predictor_model.pkl")
    print(f"   ✓ scaler.pkl")
    print(f"   ✓ encoders.pkl")
    
    return accuracy, precision, recall, f1

if __name__ == '__main__':
    train_xgboost_model()
