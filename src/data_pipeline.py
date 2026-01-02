"""
Data preprocessing pipeline using sklearn Pipeline and ColumnTransformer.
This module creates a reusable pipeline for transforming restaurant revenue data.
"""

import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.base import BaseEstimator, TransformerMixin
import joblib


class FeatureEngineeringTransformer(BaseEstimator, TransformerMixin):
    """
    Custom transformer for feature engineering.
    Adds cyclical encoding for day_of_week and customers_per_online_order.
    """
    
    def fit(self, X, y=None):
        """Fit the transformer (no-op for this transformer)."""
        return self
    
    def transform(self, X):
        """
        Transform input data by adding engineered features.
        
        Parameters:
        -----------
        X : pd.DataFrame
            Input data with original features
        
        Returns:
        --------
        pd.DataFrame
            Data with engineered features added
        """
        X = X.copy()
        
        # Feature engineering: cyclical encoding for day_of_week
        if 'day_of_week' in X.columns:
            day_mapping = {'Monday': 0, 'Tuesday': 1, 'Wednesday': 2, 'Thursday': 3,
                          'Friday': 4, 'Saturday': 5, 'Sunday': 6}
            X['day_of_week_encoded'] = X['day_of_week'].map(day_mapping)
            X['day_of_week_sin'] = np.sin(2 * np.pi * X['day_of_week_encoded'] / 7)
            X['day_of_week_cos'] = np.cos(2 * np.pi * X['day_of_week_encoded'] / 7)
            X = X.drop(['day_of_week', 'day_of_week_encoded'], axis=1)
        
        # Feature engineering: customers_per_online_order
        if 'customers' in X.columns and 'online_orders' in X.columns:
            X['customers_per_online_order'] = X['customers'] / (X['online_orders'] + 1)
        
        return X


def create_preprocessing_pipeline():
    """
    Create a preprocessing pipeline for restaurant revenue data.
    
    The pipeline includes:
    - Feature engineering (cyclical encoding for day_of_week, customers_per_online_order)
    - Missing value imputation (median for numeric, constant for categorical)
    - One-hot encoding for categorical features
    - Standard scaling for numeric features
    
    Returns:
    --------
    sklearn.Pipeline
        Preprocessing pipeline
    """
    # Define numeric and categorical columns (after feature engineering)
    numeric_features = ['customers', 'online_orders', 'avg_temp_c', 
                       'day_of_week_sin', 'day_of_week_cos', 'customers_per_online_order']
    categorical_features = ['weather', 'special_event', 'menu_type', 'time_of_day', 
                           'table_size', 'cuisine_type']
    
    # Numeric transformer: impute with median, then scale
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])
    
    # Categorical transformer: impute with constant, then one-hot encode
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
        ('onehot', OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore'))
    ])
    
    # Binary features (already encoded)
    binary_features = ['is_weekend', 'offer', 'reservation']
    binary_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median'))
    ])
    
    # Combine transformers
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features),
            ('binary', binary_transformer, binary_features)
        ],
        remainder='drop'  # Drop any remaining columns
    )
    
    # Full pipeline with feature engineering first
    pipeline = Pipeline(steps=[
        ('feature_engineering', FeatureEngineeringTransformer()),
        ('preprocessor', preprocessor)
    ])
    
    return pipeline


def preprocess_data(df, pipeline=None, fit=True):
    """
    Preprocess restaurant revenue data.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Raw restaurant data
    pipeline : sklearn.Pipeline, optional
        Preprocessing pipeline (if None, creates a new one)
    fit : bool
        Whether to fit the pipeline (True for training, False for inference)
    
    Returns:
    --------
    tuple
        (X_processed, y, pipeline) where X_processed is transformed features, y is target, and pipeline is the fitted pipeline
    """
    # Separate features and target
    feature_cols = ['customers', 'day_of_week', 'is_weekend', 'offer', 
                    'online_orders', 'weather', 'special_event', 'avg_temp_c',
                    'menu_type', 'time_of_day', 'table_size', 'reservation', 'cuisine_type']
    X = df[feature_cols].copy()
    y = df['revenue'].values if 'revenue' in df.columns else None
    
    # Create or use existing pipeline
    if pipeline is None:
        pipeline = create_preprocessing_pipeline()
    
    # Fit and transform
    if fit:
        X_processed = pipeline.fit_transform(X)
    else:
        X_processed = pipeline.transform(X)
    
    return X_processed, y, pipeline


def save_pipeline(pipeline, filepath='artifacts/pipeline.pkl'):
    """
    Save preprocessing pipeline to disk.
    
    Parameters:
    -----------
    pipeline : sklearn.Pipeline
        Preprocessing pipeline
    filepath : str
        Path to save the pipeline
    """
    import os
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    joblib.dump(pipeline, filepath)
    print(f"Pipeline saved to {filepath}")


def load_pipeline(filepath='artifacts/pipeline.pkl'):
    """
    Load preprocessing pipeline from disk.
    
    Parameters:
    -----------
    filepath : str
        Path to the saved pipeline
    
    Returns:
    --------
    sklearn.Pipeline
        Loaded preprocessing pipeline
    """
    return joblib.load(filepath)

