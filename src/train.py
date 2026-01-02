"""
Training script for restaurant revenue prediction models.
Supports multiple models with hyperparameter tuning using GridSearchCV.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os

# Set random seed for reproducibility
np.random.seed(42)

# Try to import XGBoost (optional)
try:
    from xgboost import XGBRegressor
    XGBOOST_AVAILABLE = True
except ImportError:
    XGBOOST_AVAILABLE = False
    print("Warning: XGBoost not available. Skipping XGBRegressor.")

from src.data_pipeline import preprocess_data, save_pipeline


def load_data(filepath='data/restaurant_revenue.csv'):
    """
    Load restaurant revenue data from CSV.
    
    Parameters:
    -----------
    filepath : str
        Path to the CSV file
    
    Returns:
    --------
    pd.DataFrame
        Loaded data
    """
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    return df


def train_baseline_model(X_train, y_train, X_test, y_test):
    """
    Train a baseline Linear Regression model.
    
    Parameters:
    -----------
    X_train : array-like
        Training features
    y_train : array-like
        Training target
    X_test : array-like
        Test features
    y_test : array-like
        Test target
    
    Returns:
    --------
    tuple
        (model, metrics_dict) where metrics_dict contains MAE, RMSE, R²
    """
    print("\n" + "="*50)
    print("Training Baseline Model: Linear Regression")
    print("="*50)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Metrics
    metrics = {
        'train_mae': mean_absolute_error(y_train, y_pred_train),
        'train_rmse': np.sqrt(mean_squared_error(y_train, y_pred_train)),
        'train_r2': r2_score(y_train, y_pred_train),
        'test_mae': mean_absolute_error(y_test, y_pred_test),
        'test_rmse': np.sqrt(mean_squared_error(y_test, y_pred_test)),
        'test_r2': r2_score(y_test, y_pred_test)
    }
    
    print(f"Train MAE: INR {metrics['train_mae']:.2f}")
    print(f"Train RMSE: INR {metrics['train_rmse']:.2f}")
    print(f"Train R²: {metrics['train_r2']:.4f}")
    print(f"\nTest MAE: INR {metrics['test_mae']:.2f}")
    print(f"Test RMSE: INR {metrics['test_rmse']:.2f}")
    print(f"Test R²: {metrics['test_r2']:.4f}")
    
    return model, metrics


def train_random_forest(X_train, y_train, X_test, y_test):
    """
    Train a Random Forest model with hyperparameter tuning.
    
    Parameters:
    -----------
    X_train : array-like
        Training features
    y_train : array-like
        Training target
    X_test : array-like
        Test features
    y_test : array-like
        Test target
    
    Returns:
    --------
    tuple
        (model, metrics_dict) where metrics_dict contains MAE, RMSE, R²
    """
    print("\n" + "="*50)
    print("Training Random Forest Regressor")
    print("="*50)
    
    # Define parameter grid
    param_grid = {
        'n_estimators': [100, 200],
        'max_depth': [10, 20, None],
        'min_samples_split': [2, 5],
        'min_samples_leaf': [1, 2]
    }
    
    # Base model
    base_model = RandomForestRegressor(random_state=42, n_jobs=-1)
    
    # Grid search with 5-fold CV, MAE as scoring
    grid_search = GridSearchCV(
        base_model,
        param_grid,
        cv=5,
        scoring='neg_mean_absolute_error',
        n_jobs=-1,
        verbose=1
    )
    
    grid_search.fit(X_train, y_train)
    
    # Best model
    model = grid_search.best_estimator_
    
    print(f"\nBest parameters: {grid_search.best_params_}")
    print(f"Best CV score (MAE): INR {-grid_search.best_score_:.2f}")
    
    # Predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Metrics
    metrics = {
        'train_mae': mean_absolute_error(y_train, y_pred_train),
        'train_rmse': np.sqrt(mean_squared_error(y_train, y_pred_train)),
        'train_r2': r2_score(y_train, y_pred_train),
        'test_mae': mean_absolute_error(y_test, y_pred_test),
        'test_rmse': np.sqrt(mean_squared_error(y_test, y_pred_test)),
        'test_r2': r2_score(y_test, y_pred_test)
    }
    
    print(f"\nTrain MAE: INR {metrics['train_mae']:.2f}")
    print(f"Train RMSE: INR {metrics['train_rmse']:.2f}")
    print(f"Train R²: {metrics['train_r2']:.4f}")
    print(f"\nTest MAE: INR {metrics['test_mae']:.2f}")
    print(f"Test RMSE: INR {metrics['test_rmse']:.2f}")
    print(f"Test R²: {metrics['test_r2']:.4f}")
    
    return model, metrics


def train_xgboost(X_train, y_train, X_test, y_test):
    """
    Train an XGBoost model with hyperparameter tuning.
    
    Parameters:
    -----------
    X_train : array-like
        Training features
    y_train : array-like
        Training target
    X_test : array-like
        Test features
    y_test : array-like
        Test target
    
    Returns:
    --------
    tuple
        (model, metrics_dict) where metrics_dict contains MAE, RMSE, R²
    """
    if not XGBOOST_AVAILABLE:
        return None, None
    
    print("\n" + "="*50)
    print("Training XGBoost Regressor")
    print("="*50)
    
    # Define parameter grid
    param_grid = {
        'n_estimators': [100, 200],
        'max_depth': [3, 5, 7],
        'learning_rate': [0.01, 0.1],
        'subsample': [0.8, 1.0]
    }
    
    # Base model
    base_model = XGBRegressor(random_state=42, n_jobs=-1)
    
    # Grid search with 5-fold CV, MAE as scoring
    grid_search = GridSearchCV(
        base_model,
        param_grid,
        cv=5,
        scoring='neg_mean_absolute_error',
        n_jobs=-1,
        verbose=1
    )
    
    grid_search.fit(X_train, y_train)
    
    # Best model
    model = grid_search.best_estimator_
    
    print(f"\nBest parameters: {grid_search.best_params_}")
    print(f"Best CV score (MAE): INR {-grid_search.best_score_:.2f}")
    
    # Predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Metrics
    metrics = {
        'train_mae': mean_absolute_error(y_train, y_pred_train),
        'train_rmse': np.sqrt(mean_squared_error(y_train, y_pred_train)),
        'train_r2': r2_score(y_train, y_pred_train),
        'test_mae': mean_absolute_error(y_test, y_pred_test),
        'test_rmse': np.sqrt(mean_squared_error(y_test, y_pred_test)),
        'test_r2': r2_score(y_test, y_pred_test)
    }
    
    print(f"\nTrain MAE: INR {metrics['train_mae']:.2f}")
    print(f"Train RMSE: INR {metrics['train_rmse']:.2f}")
    print(f"Train R²: {metrics['train_r2']:.4f}")
    print(f"\nTest MAE: INR {metrics['test_mae']:.2f}")
    print(f"Test RMSE: INR {metrics['test_rmse']:.2f}")
    print(f"Test R²: {metrics['test_r2']:.4f}")
    
    return model, metrics


def save_model(model, filepath='artifacts/model.pkl'):
    """
    Save trained model to disk.
    
    Parameters:
    -----------
    model : sklearn model
        Trained model
    filepath : str
        Path to save the model
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    joblib.dump(model, filepath)
    print(f"\nModel saved to {filepath}")


def main():
    """Main training function."""
    print("="*50)
    print("SmartServe: Restaurant Revenue Prediction - Training")
    print("="*50)
    
    # Load data
    print("\nLoading data...")
    df = load_data()
    print(f"Data shape: {df.shape}")
    
    # Preprocess data
    print("\nPreprocessing data...")
    X, y, pipeline = preprocess_data(df, fit=True)
    print(f"Processed features shape: {X.shape}")
    
    # Save pipeline
    save_pipeline(pipeline, 'artifacts/pipeline.pkl')
    
    # Train-test split (80-20)
    print("\nSplitting data into train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"Train set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    
    # Train models
    models = {}
    metrics_dict = {}
    
    # Baseline model
    baseline_model, baseline_metrics = train_baseline_model(
        X_train, y_train, X_test, y_test
    )
    models['baseline'] = baseline_model
    metrics_dict['baseline'] = baseline_metrics
    
    # Random Forest
    rf_model, rf_metrics = train_random_forest(
        X_train, y_train, X_test, y_test
    )
    models['random_forest'] = rf_model
    metrics_dict['random_forest'] = rf_metrics
    
    # XGBoost (if available)
    if XGBOOST_AVAILABLE:
        xgb_model, xgb_metrics = train_xgboost(
            X_train, y_train, X_test, y_test
        )
        if xgb_model is not None:
            models['xgboost'] = xgb_model
            metrics_dict['xgboost'] = xgb_metrics
    
    # Select best model based on test MAE
    print("\n" + "="*50)
    print("Model Comparison")
    print("="*50)
    best_model_name = min(metrics_dict.keys(), 
                          key=lambda k: metrics_dict[k]['test_mae'])
    best_model = models[best_model_name]
    
    print(f"\nBest model: {best_model_name}")
    print(f"Test MAE: INR {metrics_dict[best_model_name]['test_mae']:.2f}")
    print(f"Test RMSE: INR {metrics_dict[best_model_name]['test_rmse']:.2f}")
    print(f"Test R²: {metrics_dict[best_model_name]['test_r2']:.4f}")
    
    # Save best model
    save_model(best_model, 'artifacts/model.pkl')
    
    print("\nTraining completed successfully!")


if __name__ == '__main__':
    main()

