"""
Test that the trained model makes predictions correctly.
"""

import pytest
import pandas as pd
import numpy as np
import joblib
import os
from src.data_pipeline import preprocess_data


def test_model_prediction():
    """Test that model.predict returns a float and is consistent for fixed seed input."""
    # Check if model exists
    model_path = 'artifacts/model.pkl'
    if not os.path.exists(model_path):
        pytest.skip(f"Model not found at {model_path}. Please train the model first.")
    
    # Load model and pipeline
    model = joblib.load(model_path)
    pipeline = joblib.load('artifacts/pipeline.pkl')
    
    # Create fixed input data
    sample_data = pd.DataFrame({
        'customers': [150],
        'day_of_week': ['Monday'],
        'is_weekend': [0],
        'offer': [0],
        'online_orders': [50],
        'weather': ['Sunny'],
        'special_event': ['None'],
        'avg_temp_c': [27.0]
    })
    
    # Preprocess
    X_processed, _, _ = preprocess_data(sample_data, pipeline=pipeline, fit=False)
    
    # Make prediction
    prediction = model.predict(X_processed)
    
    # Check that prediction is a numpy array
    assert isinstance(prediction, np.ndarray), "Prediction should be numpy array"
    
    # Check that prediction has correct shape
    assert prediction.shape == (1,), f"Prediction shape should be (1,), got {prediction.shape}"
    
    # Check that prediction is a float (or can be converted)
    pred_value = float(prediction[0])
    assert isinstance(pred_value, (float, np.floating)), "Prediction should be a float"
    
    # Check that prediction is positive (revenue can't be negative)
    assert pred_value > 0, f"Prediction should be positive, got {pred_value}"
    
    # Check that prediction is reasonable (not too large)
    assert pred_value < 10000000, f"Prediction seems unreasonably large: {pred_value}"
    
    print(f"✓ Model prediction works: ₹{pred_value:,.2f}")


def test_model_consistency():
    """Test that model produces consistent predictions for same input."""
    # Check if model exists
    model_path = 'artifacts/model.pkl'
    if not os.path.exists(model_path):
        pytest.skip(f"Model not found at {model_path}. Please train the model first.")
    
    # Load model and pipeline
    model = joblib.load(model_path)
    pipeline = joblib.load('artifacts/pipeline.pkl')
    
    # Create fixed input data
    sample_data = pd.DataFrame({
        'customers': [200],
        'day_of_week': ['Saturday'],
        'is_weekend': [1],
        'offer': [1],
        'online_orders': [80],
        'weather': ['Sunny'],
        'special_event': ['Festival'],
        'avg_temp_c': [28.0]
    })
    
    # Preprocess
    X_processed, _, _ = preprocess_data(sample_data, pipeline=pipeline, fit=False)
    
    # Make predictions multiple times
    predictions = []
    for _ in range(5):
        pred = model.predict(X_processed)[0]
        predictions.append(pred)
    
    # All predictions should be identical (deterministic model)
    assert all(abs(p - predictions[0]) < 1e-6 for p in predictions), \
        f"Predictions should be consistent, got: {predictions}"
    
    print(f"✓ Model produces consistent predictions: ₹{predictions[0]:,.2f}")


def test_model_multiple_samples():
    """Test that model can handle multiple samples."""
    # Check if model exists
    model_path = 'artifacts/model.pkl'
    if not os.path.exists(model_path):
        pytest.skip(f"Model not found at {model_path}. Please train the model first.")
    
    # Load model and pipeline
    model = joblib.load(model_path)
    pipeline = joblib.load('artifacts/pipeline.pkl')
    
    # Create multiple samples
    sample_data = pd.DataFrame({
        'customers': [100, 150, 200, 250, 300],
        'day_of_week': ['Monday', 'Tuesday', 'Wednesday', 'Saturday', 'Sunday'],
        'is_weekend': [0, 0, 0, 1, 1],
        'offer': [0, 1, 0, 1, 0],
        'online_orders': [30, 50, 70, 100, 120],
        'weather': ['Sunny', 'Cloudy', 'Rainy', 'Sunny', 'Sunny'],
        'special_event': ['None', 'None', 'None', 'Festival', 'Holiday'],
        'avg_temp_c': [25.0, 26.0, 24.0, 28.0, 29.0]
    })
    
    # Preprocess
    X_processed, _, _ = preprocess_data(sample_data, pipeline=pipeline, fit=False)
    
    # Make predictions
    predictions = model.predict(X_processed)
    
    # Check shape
    assert predictions.shape == (5,), f"Should have 5 predictions, got {predictions.shape}"
    
    # Check all predictions are positive
    assert all(p > 0 for p in predictions), "All predictions should be positive"
    
    # Check that predictions vary (different inputs should give different outputs)
    assert len(set(np.round(predictions, 2))) > 1, "Predictions should vary for different inputs"
    
    print(f"✓ Model handles multiple samples correctly")
    print(f"  Predictions: {[f'₹{p:,.2f}' for p in predictions]}")


if __name__ == '__main__':
    test_model_prediction()
    test_model_consistency()
    test_model_multiple_samples()
    print("\nAll model prediction tests passed! ✓")

