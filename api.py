"""
FastAPI REST API for SmartServe Restaurant Revenue Prediction
Optional API implementation for deploying the model as a web service.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import joblib
import numpy as np
from src.data_pipeline import preprocess_data

# Load model and pipeline
try:
    model = joblib.load('artifacts/model.pkl')
    pipeline = joblib.load('artifacts/pipeline.pkl')
except FileNotFoundError:
    print("Warning: Model or pipeline not found. Please train the model first.")
    model = None
    pipeline = None

app = FastAPI(
    title="SmartServe Revenue Prediction API",
    description="REST API for predicting restaurant revenue based on various features",
    version="1.0.0"
)


class PredictionRequest(BaseModel):
    """Request model for revenue prediction."""
    customers: int
    day_of_week: str
    is_weekend: int
    offer: int
    online_orders: int
    weather: str
    special_event: str
    avg_temp_c: float

    class Config:
        json_schema_extra = {
            "example": {
                "customers": 200,
                "day_of_week": "Saturday",
                "is_weekend": 1,
                "offer": 0,
                "online_orders": 80,
                "weather": "Sunny",
                "special_event": "Festival",
                "avg_temp_c": 28.0
            }
        }


class PredictionResponse(BaseModel):
    """Response model for revenue prediction."""
    predicted_revenue: float
    confidence_interval_lower: float
    confidence_interval_upper: float
    currency: str = "INR"


@app.get("/")
def read_root():
    """Root endpoint."""
    return {
        "message": "SmartServe Revenue Prediction API",
        "version": "1.0.0",
        "endpoints": {
            "/predict": "POST - Predict revenue",
            "/health": "GET - Health check",
            "/docs": "GET - API documentation"
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint."""
    if model is None or pipeline is None:
        return {"status": "unhealthy", "reason": "Model not loaded"}
    return {"status": "healthy", "model_loaded": True}


@app.post("/predict", response_model=PredictionResponse)
def predict_revenue(request: PredictionRequest):
    """
    Predict restaurant revenue based on input features.
    
    Parameters:
    -----------
    request : PredictionRequest
        Input features for prediction
    
    Returns:
    --------
    PredictionResponse
        Predicted revenue with confidence interval
    """
    if model is None or pipeline is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please train the model first."
        )
    
    try:
        # Validate inputs
        if request.customers < 0 or request.customers > 500:
            raise HTTPException(
                status_code=400,
                detail="Customers must be between 0 and 500"
            )
        
        if request.day_of_week not in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']:
            raise HTTPException(
                status_code=400,
                detail="Invalid day_of_week. Must be a weekday name."
            )
        
        if request.weather not in ['Sunny', 'Cloudy', 'Rainy']:
            raise HTTPException(
                status_code=400,
                detail="Invalid weather. Must be 'Sunny', 'Cloudy', or 'Rainy'"
            )
        
        if request.special_event not in ['None', 'Festival', 'Sports', 'Holiday']:
            raise HTTPException(
                status_code=400,
                detail="Invalid special_event. Must be 'None', 'Festival', 'Sports', or 'Holiday'"
            )
        
        # Prepare input data
        input_data = pd.DataFrame({
            'customers': [request.customers],
            'day_of_week': [request.day_of_week],
            'is_weekend': [request.is_weekend],
            'offer': [request.offer],
            'online_orders': [request.online_orders],
            'weather': [request.weather],
            'special_event': [request.special_event],
            'avg_temp_c': [request.avg_temp_c]
        })
        
        # Preprocess and predict
        X_processed, _, _ = preprocess_data(input_data, pipeline=pipeline, fit=False)
        prediction = model.predict(X_processed)[0]
        
        # Calculate confidence interval (approximate)
        # Using 10% of prediction as standard error
        std_error = prediction * 0.1
        lower = max(0, prediction - 1.96 * std_error)  # 95% CI
        upper = prediction + 1.96 * std_error
        
        return PredictionResponse(
            predicted_revenue=float(prediction),
            confidence_interval_lower=float(lower),
            confidence_interval_upper=float(upper),
            currency="INR"
        )
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction error: {str(e)}")


@app.get("/model/info")
def model_info():
    """Get information about the loaded model."""
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    info = {
        "model_type": type(model).__name__,
        "has_feature_importance": hasattr(model, 'feature_importances_')
    }
    
    if hasattr(model, 'feature_importances_'):
        info["n_features"] = len(model.feature_importances_)
    
    return info


# To run: uvicorn api:app --reload
# Or: python -m uvicorn api:app --host 0.0.0.0 --port 8000

