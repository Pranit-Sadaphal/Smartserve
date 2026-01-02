"""
Test that the preprocessing pipeline transforms data to expected shape.
"""

import pytest
import pandas as pd
import numpy as np
from src.data_pipeline import preprocess_data, create_preprocessing_pipeline


def test_pipeline_shape():
    """Test that pipeline transforms a sample row to expected shape."""
    # Create sample input data
    sample_data = pd.DataFrame({
        'customers': [150],
        'day_of_week': ['Monday'],
        'is_weekend': [0],
        'offer': [0],
        'online_orders': [50],
        'weather': ['Sunny'],
        'special_event': ['None'],
        'avg_temp_c': [27.0],
        'revenue': [90000.0]  # Target (will be separated)
    })
    
    # Preprocess data
    X_processed, y, pipeline = preprocess_data(sample_data, fit=True)
    
    # Check that X_processed is 2D array
    assert X_processed.ndim == 2, "Processed features should be 2D"
    
    # Check that we have one sample
    assert X_processed.shape[0] == 1, "Should have 1 sample"
    
    # Check that we have multiple features (after encoding)
    assert X_processed.shape[1] > 5, "Should have multiple features after encoding"
    
    # Check that y is 1D array
    assert y.ndim == 1, "Target should be 1D"
    assert len(y) == 1, "Should have 1 target value"
    assert y[0] == 90000.0, "Target value should match input"
    
    print(f"✓ Pipeline transforms data correctly: {X_processed.shape}")


def test_pipeline_consistency():
    """Test that pipeline produces consistent results for same input."""
    # Create sample input data
    sample_data = pd.DataFrame({
        'customers': [150, 200],
        'day_of_week': ['Monday', 'Saturday'],
        'is_weekend': [0, 1],
        'offer': [0, 1],
        'online_orders': [50, 80],
        'weather': ['Sunny', 'Rainy'],
        'special_event': ['None', 'Festival'],
        'avg_temp_c': [27.0, 25.0],
        'revenue': [90000.0, 150000.0]
    })
    
    # Preprocess data twice
    X1, y1, pipeline1 = preprocess_data(sample_data, fit=True)
    X2, y2, pipeline2 = preprocess_data(sample_data, pipeline=pipeline1, fit=False)
    
    # Check consistency
    np.testing.assert_array_almost_equal(X1, X2, decimal=5)
    np.testing.assert_array_equal(y1, y2)
    
    print("✓ Pipeline produces consistent results")


if __name__ == '__main__':
    test_pipeline_shape()
    test_pipeline_consistency()
    print("\nAll pipeline shape tests passed! ✓")

