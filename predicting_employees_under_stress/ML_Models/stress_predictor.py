"""
Machine Learning Models for Stress Prediction
Implements XGBoost for optimized accuracy
"""

import pickle
import os
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import xgboost as xgb

# Feature columns that should match the Employee model
FEATURE_COLUMNS = [
    'age', 'gender', 'education_level', 'marital_status',
    'working_hours', 'flexible_timings', 'workload_level',
    'performance_rating', 'years_at_company', 'training_time',
    'companies_worked', 'monthly_income', 'salary_hike_percentage',
    'work_satisfaction', 'department', 'region', 'recruitment_channel'
]

TARGET_COLUMN = 'stress_level'


class StressPredictor:
    """Main class for stress prediction using XGBoost - Optimized for efficiency"""
    
    def __init__(self, model_path='ML_Models', cache_predictions=True):
        self.model_path = model_path
        self.xgb_model = None
        self.scaler = None
        self.label_encoders = {}
        self.feature_columns = FEATURE_COLUMNS
        self.cache_predictions = cache_predictions
        self._prediction_cache = {}  # Cache for identical prediction inputs
        
        # Create model directory if it doesn't exist
        if not os.path.exists(model_path):
            os.makedirs(model_path)
    
    def preprocess_data(self, data, fit=False):
        """Preprocess and encode the input data"""
        df = data.copy() if isinstance(data, pd.DataFrame) else pd.DataFrame(data)
        
        # Categorical columns to encode
        categorical_columns = ['gender', 'education_level', 'marital_status', 
                              'workload_level', 'department', 'region', 'recruitment_channel']
        
        # Encode categorical features
        for col in categorical_columns:
            if col in df.columns:
                if fit:
                    self.label_encoders[col] = LabelEncoder()
                    df[col] = self.label_encoders[col].fit_transform(df[col].astype(str))
                else:
                    df[col] = self.label_encoders[col].transform(df[col].astype(str))
        
        # Normalize numerical features
        numerical_columns = ['age', 'working_hours', 'performance_rating', 
                           'years_at_company', 'training_time', 'companies_worked',
                           'monthly_income', 'salary_hike_percentage', 'work_satisfaction']
        
        if fit:
            self.scaler = StandardScaler()
            df[numerical_columns] = self.scaler.fit_transform(df[numerical_columns])
        else:
            df[numerical_columns] = self.scaler.transform(df[numerical_columns])
        
        # Convert boolean to int
        if 'flexible_timings' in df.columns:
            df['flexible_timings'] = df['flexible_timings'].astype(int)
        
        return df
    
    def build_models(self):
        """Build optimized XGBoost model with efficient hyperparameters"""
        # XGBoost classifier optimized for both accuracy and inference speed
        # Reduced n_estimators and max_depth for faster predictions while maintaining accuracy
        self.xgb_model = xgb.XGBClassifier(
            n_estimators=50,              # Reduced from 100 - 50 trees is sufficient for this dataset
            max_depth=4,                  # Reduced from 6 - shallower trees = faster inference
            learning_rate=0.1,
            subsample=0.8,
            colsample_bytree=0.8,
            gamma=0.5,
            min_child_weight=1,
            tree_method='hist',           # Faster tree building method
            objective='binary:logistic',
            random_state=42,
            eval_metric='logloss',
            n_jobs=-1,                    # Use all CPU cores for parallel processing
            verbosity=0                   # Suppress verbose output
        )
        
        return self.xgb_model
    
    def train(self, X_train, y_train):
        """Train the XGBoost model"""
        self.build_models()
        self.xgb_model.fit(X_train, y_train, verbose=False)
    
    def predict(self, X):
        """Make predictions using XGBoost"""
        return self.xgb_model.predict(X)
    
    def predict_individual(self, X):
        """Get prediction confidence from XGBoost"""
        # Return probability for each class
        probabilities = self.xgb_model.predict_proba(X)[0]
        predictions = {
            'xgboost': self.xgb_model.predict(X)[0],
            'confidence_prob': float(np.max(probabilities))
        }
        return predictions
    
    def get_confidence(self, X):
        """Get confidence score from XGBoost probability"""
        probabilities = self.xgb_model.predict_proba(X)[0]
        confidence = np.max(probabilities)
        return confidence
    
    def save_model(self):
        """Save trained XGBoost model to disk"""
        model_file = os.path.join(self.model_path, 'stress_predictor_model.pkl')
        scaler_file = os.path.join(self.model_path, 'scaler.pkl')
        encoders_file = os.path.join(self.model_path, 'encoders.pkl')
        
        with open(model_file, 'wb') as f:
            pickle.dump(self.xgb_model, f)
        
        with open(scaler_file, 'wb') as f:
            pickle.dump(self.scaler, f)
        
        with open(encoders_file, 'wb') as f:
            pickle.dump(self.label_encoders, f)
    
    def load_model(self):
        """Load trained XGBoost model from disk"""
        model_file = os.path.join(self.model_path, 'stress_predictor_model.pkl')
        scaler_file = os.path.join(self.model_path, 'scaler.pkl')
        encoders_file = os.path.join(self.model_path, 'encoders.pkl')
        
        if os.path.exists(model_file):
            with open(model_file, 'rb') as f:
                self.xgb_model = pickle.load(f)
        
        if os.path.exists(scaler_file):
            with open(scaler_file, 'rb') as f:
                self.scaler = pickle.load(f)
        
        if os.path.exists(encoders_file):
            with open(encoders_file, 'rb') as f:
                self.label_encoders = pickle.load(f)
    
    def evaluate(self, X_test, y_test):
        """Evaluate model performance"""
        y_pred = self.predict(X_test)
        
        metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted', zero_division=0),
            'recall': recall_score(y_test, y_pred, average='weighted', zero_division=0),
            'f1_score': f1_score(y_test, y_pred, average='weighted', zero_division=0)
        }
        
        return metrics


def train_from_csv(csv_path, model_path='ML_Models'):
    """Train model from a CSV file"""
    # Read the CSV
    df = pd.read_csv(csv_path)
    
    # Prepare features and target
    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Create and train predictor
    predictor = StressPredictor(model_path=model_path)
    X_train_processed = predictor.preprocess_data(X_train, fit=True)
    X_test_processed = predictor.preprocess_data(X_test, fit=False)
    
    predictor.train(X_train_processed, y_train)
    
    # Evaluate
    metrics = predictor.evaluate(X_test_processed, y_test)
    
    # Save models
    predictor.save_model()
    
    return predictor, metrics
