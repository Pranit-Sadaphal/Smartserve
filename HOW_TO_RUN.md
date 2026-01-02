# 🚀 How to Run SmartServe (With New Features)

## Quick Start - 3 Steps

### Step 1: Regenerate Data (with new features)
```bash
python scripts/generate_synthetic_data.py
```

### Step 2: Train Model (with new features)
```bash
python -m src.train
```

### Step 3: Run Streamlit App
```bash
python -m streamlit run app.py
```

Then open: `http://localhost:8501`

---

## 📋 Complete Step-by-Step

### 1. Open Command Prompt or PowerShell

### 2. Navigate to your project folder:
```bash
cd "C:\Users\prani\onedrive2\OneDrive\Desktop\SmartServe"
```

### 3. Regenerate data with new features:
```bash
python scripts/generate_synthetic_data.py
```
**Wait for:** "Dataset saved to data/restaurant_revenue.csv"

### 4. Train the model:
```bash
python -m src.train
```
**Wait for:** "Training completed successfully!"

### 5. Start the app:
```bash
python -m streamlit run app.py
```
**Wait for:** Browser to open automatically at `http://localhost:8501`

---

## 🎯 One-Line Command (All Steps)

```bash
cd "C:\Users\prani\onedrive2\OneDrive\Desktop\SmartServe" && python scripts/generate_synthetic_data.py && python -m src.train && python -m streamlit run app.py
```

---

## ✅ What You'll See

After running the app, you'll see:

**Left Sidebar:**
- Date selector
- Customer count
- Online orders
- Weather, Special events
- **NEW:** Menu Type, Time of Day, Table Size, Reservation, Cuisine Type

**Main Area:**
- Predicted revenue
- Input summary
- Visualizations

---

## 🔄 If You Already Have Data

If you've already generated data before, you **MUST** regenerate it to include the new features:

```bash
python scripts/generate_synthetic_data.py
python -m src.train
```

The old model won't work with the new features!

---

## 🐛 Troubleshooting

**Error: "Model not found"**
- Run: `python -m src.train`

**Error: "streamlit" not recognized**
- Use: `python -m streamlit run app.py`

**App won't start?**
- Check if port 8501 is free
- Try: `python -m streamlit run app.py --server.port 8502`

---

## 📝 Quick Reference

**Every time you want to run the app:**

```bash
cd "C:\Users\prani\onedrive2\OneDrive\Desktop\SmartServe"
python -m streamlit run app.py
```

**If you change code or features, retrain:**
```bash
python scripts/generate_synthetic_data.py
python -m src.train
```

---

**That's it! 🎉**


