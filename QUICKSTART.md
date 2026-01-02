# SmartServe Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Generate Data
```bash
python scripts/generate_synthetic_data.py
```
This creates `data/restaurant_revenue.csv` with 730 days of restaurant data.

### Step 2: Train Model
```bash
python -m src.train
```
This trains multiple models, selects the best one, and saves it to `artifacts/model.pkl`.

### Step 3: Run Streamlit App
```bash
streamlit run app.py
```
Open your browser to `http://localhost:8501` and start making predictions!

## 📊 Run the Notebook

For detailed EDA and modeling:
```bash
jupyter notebook notebook.ipynb
```

## 🧪 Run Tests

```bash
pytest tests/
```

## 🐳 Docker (Optional)

```bash
# Build image
docker build -t smartserve .

# Run container
docker run -p 8501:8501 smartserve
```

## 📝 Example Usage

### Python API
```python
import pandas as pd
import joblib
from src.data_pipeline import preprocess_data

# Load model
model = joblib.load('artifacts/model.pkl')
pipeline = joblib.load('artifacts/pipeline.pkl')

# Predict
input_data = pd.DataFrame({
    'customers': [200],
    'day_of_week': ['Saturday'],
    'is_weekend': [1],
    'offer': [0],
    'online_orders': [80],
    'weather': ['Sunny'],
    'special_event': ['Festival'],
    'avg_temp_c': [28.0]
})

X, _, _ = preprocess_data(input_data, pipeline=pipeline, fit=False)
prediction = model.predict(X)[0]
print(f"Predicted Revenue: ₹{prediction:,.2f}")
```

### FastAPI (Optional)
```bash
# Install FastAPI
pip install fastapi uvicorn

# Run API
uvicorn api:app --reload

# Access docs at http://localhost:8000/docs
```

## ✅ Checklist

- [x] Data generated (`data/restaurant_revenue.csv`)
- [x] Model trained (`artifacts/model.pkl`)
- [x] Pipeline saved (`artifacts/pipeline.pkl`)
- [x] Streamlit app running
- [x] Tests passing

## 🎯 Next Steps

1. Explore the notebook for detailed analysis
2. Try different scenarios in the Streamlit app
3. Check `examples/predictions.json` for sample predictions
4. Review `slide_contents.md` for presentation material

Happy predicting! 🍽️

