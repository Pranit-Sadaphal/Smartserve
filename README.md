# SmartServe: Restaurant Revenue Prediction System

🍽️ **SmartServe** is a complete end-to-end machine learning project for predicting restaurant revenue based on various features like customer count, weather, special events, and more.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Model Training](#model-training)
- [Streamlit App](#streamlit-app)
- [Docker Deployment](#docker-deployment)
- [Testing](#testing)
- [Project Components](#project-components)
- [Key Insights](#key-insights)

## 🎯 Overview

SmartServe uses machine learning to predict restaurant revenue based on:
- Number of customers
- Day of week and weekend status
- Weather conditions
- Special events (festivals, holidays, sports)
- Temperature
- Online orders
- Special offers

The system includes:
- ✅ Synthetic data generation
- ✅ Comprehensive EDA (Exploratory Data Analysis)
- ✅ Preprocessing pipeline with feature engineering
- ✅ Multiple ML models (Linear Regression, Random Forest, XGBoost)
- ✅ Hyperparameter tuning with GridSearchCV
- ✅ Interactive Streamlit web app
- ✅ Unit tests
- ✅ Docker containerization
- ✅ Complete documentation

## ✨ Features

- **Automated Data Pipeline**: Reproducible data generation and preprocessing
- **Multiple Models**: Baseline and advanced models with hyperparameter tuning
- **Interactive Web App**: User-friendly Streamlit interface for predictions
- **Feature Engineering**: Cyclical encoding, derived features
- **Model Evaluation**: Comprehensive metrics (MAE, RMSE, R²) and visualizations
- **Production Ready**: Dockerized, tested, and documented

## 📁 Project Structure

```
SmartServe/
├── data/                      # Dataset directory
│   └── restaurant_revenue.csv # Generated dataset
├── src/                       # Source code package
│   ├── __init__.py
│   ├── data_pipeline.py      # Preprocessing pipeline
│   └── train.py              # Training script
├── scripts/                   # Utility scripts
│   └── generate_synthetic_data.py
├── artifacts/                 # Saved models and pipelines
│   ├── model.pkl             # Trained model
│   └── pipeline.pkl          # Preprocessing pipeline
├── tests/                     # Unit tests
│   ├── __init__.py
│   ├── test_pipeline_shape.py
│   └── test_model_prediction.py
├── notebooks/                 # Jupyter notebooks
│   └── 01_deployment_demo.ipynb
├── examples/                  # Example files
│   └── predictions.json
├── notebook.ipynb            # Main EDA and modeling notebook
├── app.py                    # Streamlit web app
├── requirements.txt          # Python dependencies
├── Dockerfile               # Docker configuration
└── README.md                # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project

```bash
cd SmartServe
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## 🏃 Quick Start

### 1. Generate Dataset

```bash
python scripts/generate_synthetic_data.py
```

This creates `data/restaurant_revenue.csv` with 2 years of synthetic restaurant data.

### 2. Train Models

```bash
python -m src.train
```

This will:
- Load and preprocess the data
- Train multiple models (Linear Regression, Random Forest, XGBoost)
- Perform hyperparameter tuning
- Save the best model to `artifacts/model.pkl`
- Save the preprocessing pipeline to `artifacts/pipeline.pkl`

### 3. Run Streamlit App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### 4. Run Unit Tests

```bash
pytest tests/
```

Or run individual test files:

```bash
python tests/test_pipeline_shape.py
python tests/test_model_prediction.py
```

## 📖 Usage

### Interactive Prediction (Streamlit App)

1. **Launch the app**: `streamlit run app.py`
2. **Input features** in the sidebar:
   - Select date (auto-calculates day of week and weekend status)
   - Enter number of customers (0-500)
   - Enter online orders
   - Set temperature slider
   - Choose weather condition
   - Select special event
   - Toggle special offer
3. **View prediction** with 95% confidence interval
4. **Explore visualizations**:
   - Historical revenue comparison
   - Feature importance
   - Revenue drivers

### Programmatic Usage

```python
import pandas as pd
import joblib
from src.data_pipeline import preprocess_data

# Load model and pipeline
model = joblib.load('artifacts/model.pkl')
pipeline = joblib.load('artifacts/pipeline.pkl')

# Prepare input data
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

# Preprocess and predict
X_processed, _, _ = preprocess_data(input_data, pipeline=pipeline, fit=False)
prediction = model.predict(X_processed)[0]

print(f"Predicted Revenue: ₹{prediction:,.2f}")
```

## 🎓 Model Training

### Training Process

The training script (`src/train.py`) performs:

1. **Data Loading**: Reads `data/restaurant_revenue.csv`
2. **Preprocessing**: Applies feature engineering and transformations
3. **Train-Test Split**: 80-20 split with random seed 42
4. **Model Training**:
   - **Baseline**: Linear Regression
   - **Advanced**: Random Forest with GridSearchCV
   - **Advanced**: XGBoost with GridSearchCV (if available)
5. **Model Selection**: Chooses best model based on test MAE
6. **Model Saving**: Saves best model and pipeline

### Hyperparameter Tuning

- **Random Forest**: `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf`
- **XGBoost**: `n_estimators`, `max_depth`, `learning_rate`, `subsample`
- **Cross-Validation**: 5-fold CV
- **Scoring Metric**: MAE (Mean Absolute Error)

### Reproducibility

All random seeds are set to 42 for reproducibility:
- NumPy: `np.random.seed(42)`
- Scikit-learn: `random_state=42`
- Train-test split: `random_state=42`

## 🌐 Streamlit App

### Features

- **Interactive Inputs**: Date picker, sliders, dropdowns, checkboxes
- **Real-time Prediction**: Instant revenue prediction with confidence intervals
- **Visualizations**:
  - Historical revenue trends
  - Feature importance charts
  - Revenue driver analysis
- **Quick Presets**: One-click scenarios (Weekend Festival, Weekday Offer, Rainy Day)

### Accessing the App

```bash
streamlit run app.py
```

Navigate to `http://localhost:8501` in your browser.

## 🐳 Docker Deployment

### Build Docker Image

```bash
docker build -t smartserve:latest .
```

### Run Container

```bash
docker run -p 8501:8501 smartserve:latest
```

**Note**: Before running the container, ensure you have:
1. Generated the dataset: `python scripts/generate_synthetic_data.py`
2. Trained the model: `python -m src.train`

Or uncomment the training commands in the Dockerfile to auto-generate and train on build.

### Docker Compose (Optional)

Create `docker-compose.yml`:

```yaml
version: '3.8'
services:
  smartserve:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./artifacts:/app/artifacts
      - ./data:/app/data
```

Run with: `docker-compose up`

## 🧪 Testing

### Run All Tests

```bash
pytest tests/
```

### Run Specific Tests

```bash
# Test pipeline shape
pytest tests/test_pipeline_shape.py

# Test model predictions
pytest tests/test_model_prediction.py
```

### Test Coverage

- ✅ Pipeline transforms data to expected shape
- ✅ Pipeline produces consistent results
- ✅ Model makes valid predictions (float, positive, reasonable)
- ✅ Model produces consistent predictions for same input
- ✅ Model handles multiple samples correctly

## 📊 Project Components

### 1. Data Generation (`scripts/generate_synthetic_data.py`)

Generates realistic synthetic restaurant data with:
- 2 years of daily records (730 days)
- Correlations between features and revenue
- Seasonal patterns (monsoon season, temperature variations)
- Event distributions (weekends, holidays, festivals)

### 2. Preprocessing Pipeline (`src/data_pipeline.py`)

- **Feature Engineering**:
  - Cyclical encoding for day of week (sin/cos)
  - Customers per online order ratio
- **Transformations**:
  - Missing value imputation (median for numeric, constant for categorical)
  - One-hot encoding for categorical features
  - Standard scaling for numeric features

### 3. Training Script (`src/train.py`)

- Modular training pipeline
- Multiple model comparison
- Hyperparameter tuning
- Model persistence

### 4. Jupyter Notebook (`notebook.ipynb`)

Comprehensive EDA and modeling:
- Data overview and statistics
- Correlation analysis
- Distribution plots
- Box plots by categories
- Model training and evaluation
- Residual analysis
- Feature importance

### 5. Streamlit App (`app.py`)

Interactive web interface for:
- Input feature specification
- Real-time revenue prediction
- Visualization of results
- Historical comparison

## 💡 Key Insights

From the EDA, we discovered:

1. **Weekend Effect**: Revenue is 30-40% higher on weekends
2. **Weather Impact**: Sunny days show 15-20% higher revenue than rainy days
3. **Special Events**: Festivals can boost revenue by 30-50%
4. **Customer Correlation**: Strong positive correlation (r > 0.8) with revenue
5. **Offer Strategy**: Offers increase volume but may reduce per-customer revenue

## 🔧 Retraining the Model

To retrain with new data or different parameters:

1. **Update dataset**: Modify `scripts/generate_synthetic_data.py` or replace `data/restaurant_revenue.csv`
2. **Run training**: `python -m src.train`
3. **Model will be saved**: Automatically to `artifacts/model.pkl`

## 📝 Example Commands

```bash
# Generate data
python scripts/generate_synthetic_data.py

# Train model
python -m src.train

# Run Streamlit app
streamlit run app.py

# Run tests
pytest tests/

# Run notebook (in Jupyter)
jupyter notebook notebook.ipynb

# Docker build and run
docker build -t smartserve .
docker run -p 8501:8501 smartserve
```

## 🛠️ Troubleshooting

### Model Not Found Error

If you see "Model not found", run:
```bash
python -m src.train
```

### Import Errors

Ensure you're in the project root directory and have installed dependencies:
```bash
pip install -r requirements.txt
```

### Streamlit Port Already in Use

Use a different port:
```bash
streamlit run app.py --server.port 8502
```

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## 👥 Contributing

This is a complete project template. Feel free to:
- Add more features
- Improve model performance
- Enhance the UI
- Add more visualizations

## 📧 Contact

For questions or issues, please refer to the project documentation or create an issue in the repository.

---

**Built with ❤️ using Python, scikit-learn, XGBoost, and Streamlit**

