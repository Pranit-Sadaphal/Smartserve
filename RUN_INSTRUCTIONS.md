# 🚀 How to Run SmartServe

## Quick Start (3 Steps)

### ✅ Step 1: Generate Data
```bash
python scripts/generate_synthetic_data.py
```
**Output:** Creates `data/restaurant_revenue.csv` with 730 days of data

### ✅ Step 2: Train Model
```bash
python -m src.train
```
**Output:** 
- Trains multiple models (Linear Regression, Random Forest, XGBoost)
- Selects best model based on test MAE
- Saves to `artifacts/model.pkl` and `artifacts/pipeline.pkl`

### ✅ Step 3: Run Streamlit App
```bash
streamlit run app.py
```
**Output:** Opens web app at `http://localhost:8501`

---

## 📊 Alternative: Run Jupyter Notebook

For detailed EDA and step-by-step analysis:
```bash
jupyter notebook notebook.ipynb
```

---

## 🧪 Run Tests

```bash
pytest tests/
```

Or run individual tests:
```bash
python tests/test_pipeline_shape.py
python tests/test_model_prediction.py
```

---

## 🌐 Optional: FastAPI REST API

```bash
uvicorn api:app --reload
```

Then visit: `http://localhost:8000/docs` for interactive API documentation

---

## 🐳 Docker (Optional)

```bash
# Build image
docker build -t smartserve .

# Run container
docker run -p 8501:8501 smartserve
```

---

## 📝 What Each Command Does

| Command | Purpose | Output |
|---------|---------|--------|
| `python scripts/generate_synthetic_data.py` | Generate synthetic restaurant data | `data/restaurant_revenue.csv` |
| `python -m src.train` | Train ML models and select best | `artifacts/model.pkl`, `artifacts/pipeline.pkl` |
| `streamlit run app.py` | Launch interactive web app | Web interface at localhost:8501 |
| `pytest tests/` | Run unit tests | Test results |
| `jupyter notebook notebook.ipynb` | Open EDA notebook | Jupyter interface |

---

## ⚠️ Troubleshooting

**Issue:** `ModuleNotFoundError`
- **Solution:** Run `pip install -r requirements.txt`

**Issue:** `Model not found`
- **Solution:** Run `python -m src.train` first

**Issue:** Unicode encoding error (Windows)
- **Solution:** Already fixed - uses "INR" instead of ₹ symbol

**Issue:** Port 8501 already in use
- **Solution:** Use `streamlit run app.py --server.port 8502`

---

## ✅ Success Checklist

- [x] Dependencies installed (`pip install -r requirements.txt`)
- [x] Data generated (`data/restaurant_revenue.csv` exists)
- [x] Model trained (`artifacts/model.pkl` exists)
- [x] Pipeline saved (`artifacts/pipeline.pkl` exists)
- [x] Streamlit app running (browser opens automatically)

---

**You're all set! 🎉**

