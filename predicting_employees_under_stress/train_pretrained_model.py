"""
Script to train and save a pretrained model for immediate use
Run this once to create the pretrained model
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ML_Models.stress_predictor import train_from_csv
import pandas as pd

def create_pretrained_model():
    """Train model using sample dataset and save it"""
    
    # Path to dataset
    dataset_path = os.path.join(os.path.dirname(__file__), 'Employee_Datasets.csv')
    
    if not os.path.exists(dataset_path):
        print(f"Error: Dataset not found at {dataset_path}")
        return False
    
    print("📚 Loading Employee Dataset...")
    df = pd.read_csv(dataset_path)
    print(f"✓ Loaded {len(df)} employee records")
    
    print("\n🤖 Training pretrained model...")
    try:
        predictor, metrics = train_from_csv(
            dataset_path, 
            os.path.join(os.path.dirname(__file__), 'ML_Models')
        )
        
        print("\n✅ Model Training Complete!")
        print(f"   Accuracy:  {metrics['accuracy']:.4f} ({metrics['accuracy']*100:.2f}%)")
        print(f"   Precision: {metrics['precision']:.4f}")
        print(f"   Recall:    {metrics['recall']:.4f}")
        print(f"   F1 Score:  {metrics['f1_score']:.4f}")
        
        print("\n💾 Pretrained model saved to ML_Models/")
        print("   ✓ stress_predictor_model.pkl")
        print("   ✓ scaler.pkl")
        print("   ✓ encoders.pkl")
        
        return True
    
    except Exception as e:
        print(f"\n❌ Error training model: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = create_pretrained_model()
    sys.exit(0 if success else 1)
