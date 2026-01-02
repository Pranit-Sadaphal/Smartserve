"""
SmartServe: Restaurant Revenue Prediction Streamlit App
Interactive web application for predicting restaurant revenue based on various features.
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os

# Set page config
st.set_page_config(
    page_title="SmartServe - Restaurant Revenue Prediction",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .prediction-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #1f77b4;
        text-align: center;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🍽️ SmartServe: Restaurant Revenue Prediction</h1>', unsafe_allow_html=True)
st.markdown("---")

# Load model and pipeline
@st.cache_resource
def load_model_and_pipeline():
    """Load the trained model and preprocessing pipeline."""
    try:
        model = joblib.load('artifacts/model.pkl')
        pipeline = joblib.load('artifacts/pipeline.pkl')
        return model, pipeline
    except FileNotFoundError:
        st.error("Model or pipeline not found. Please run training first!")
        st.stop()

model, pipeline = load_model_and_pipeline()

# Sidebar for inputs
st.sidebar.header("📊 Input Features")

# Date selector
# Use a date within the valid range (default to 2024-01-01 if current date is out of range)
default_date = datetime.now().date()
if default_date < datetime(2022, 1, 1).date() or default_date > datetime(2024, 12, 31).date():
    default_date = datetime(2024, 1, 1).date()

selected_date = st.sidebar.date_input(
    "Select Date",
    value=default_date,
    min_value=datetime(2022, 1, 1).date(),
    max_value=datetime(2024, 12, 31).date()
)

# Day of week (auto-calculated from date)
day_of_week = selected_date.strftime('%A')
is_weekend = 1 if selected_date.weekday() >= 5 else 0

st.sidebar.info(f"**Day of Week:** {day_of_week}\n\n**Is Weekend:** {'Yes' if is_weekend else 'No'}")

# Numeric inputs
customers = st.sidebar.number_input(
    "Number of Customers",
    min_value=0,
    max_value=500,
    value=150,
    step=10,
    help="Expected number of customers (0-500)"
)

online_orders = st.sidebar.number_input(
    "Online Orders",
    min_value=0,
    max_value=200,
    value=50,
    step=5,
    help="Number of online orders"
)

avg_temp_c = st.sidebar.slider(
    "Average Temperature (°C)",
    min_value=15.0,
    max_value=45.0,
    value=27.0,
    step=0.5,
    help="Average temperature in Celsius"
)

# Categorical inputs
offer = st.sidebar.radio(
    "Special Offer Available?",
    options=[0, 1],
    format_func=lambda x: "Yes" if x == 1 else "No",
    help="Whether a special offer/discount is available"
)

weather = st.sidebar.selectbox(
    "Weather Condition",
    options=['Sunny', 'Cloudy', 'Rainy'],
    index=0,
    help="Current weather condition"
)

special_event = st.sidebar.selectbox(
    "Special Event",
    options=['None', 'Festival', 'Sports', 'Holiday'],
    index=0,
    help="Any special event happening"
)

# New features
st.sidebar.markdown("---")
st.sidebar.subheader("🍽️ Menu & Dining Details")

menu_type = st.sidebar.selectbox(
    "Menu Type",
    options=['Starter', 'Main Course', 'Dessert', 'Beverage'],
    index=1,
    help="Type of menu item being ordered"
)

time_of_day = st.sidebar.selectbox(
    "Time of Day",
    options=['Breakfast', 'Lunch', 'Dinner'],
    index=1,
    help="Meal time period"
)

table_size = st.sidebar.selectbox(
    "Table Size",
    options=['Small', 'Medium', 'Large'],
    index=1,
    help="Size of dining table (Small: 1-2, Medium: 3-4, Large: 5+)"
)

reservation = st.sidebar.radio(
    "Reservation Made?",
    options=[0, 1],
    format_func=lambda x: "Yes" if x == 1 else "No",
    help="Whether customer made a reservation"
)

cuisine_type = st.sidebar.selectbox(
    "Cuisine Type",
    options=['Indian', 'Italian', 'Chinese', 'Continental'],
    index=0,
    help="Type of cuisine served"
)

# Preset scenarios
st.sidebar.markdown("---")
st.sidebar.subheader("🎯 Quick Presets")

if st.sidebar.button("Weekend Festival (High Revenue)"):
    st.session_state.customers = 300
    st.session_state.online_orders = 120
    st.session_state.offer = 0
    st.session_state.weather = 'Sunny'
    st.session_state.special_event = 'Festival'
    st.session_state.avg_temp_c = 28.0
    st.session_state.menu_type = 'Main Course'
    st.session_state.time_of_day = 'Dinner'
    st.session_state.table_size = 'Large'
    st.session_state.reservation = 1
    st.session_state.cuisine_type = 'Italian'
    st.rerun()

if st.sidebar.button("Weekday with Offer"):
    st.session_state.customers = 180
    st.session_state.online_orders = 70
    st.session_state.offer = 1
    st.session_state.weather = 'Cloudy'
    st.session_state.special_event = 'None'
    st.session_state.avg_temp_c = 25.0
    st.session_state.menu_type = 'Main Course'
    st.session_state.time_of_day = 'Lunch'
    st.session_state.table_size = 'Medium'
    st.session_state.reservation = 0
    st.session_state.cuisine_type = 'Indian'
    st.rerun()

if st.sidebar.button("Rainy Day (Low Revenue)"):
    st.session_state.customers = 100
    st.session_state.online_orders = 40
    st.session_state.offer = 0
    st.session_state.weather = 'Rainy'
    st.session_state.special_event = 'None'
    st.session_state.avg_temp_c = 22.0
    st.session_state.menu_type = 'Starter'
    st.session_state.time_of_day = 'Breakfast'
    st.session_state.table_size = 'Small'
    st.session_state.reservation = 0
    st.session_state.cuisine_type = 'Indian'
    st.rerun()

# Use session state values if set
if 'customers' in st.session_state:
    customers = st.session_state.customers
if 'online_orders' in st.session_state:
    online_orders = st.session_state.online_orders
if 'offer' in st.session_state:
    offer = st.session_state.offer
if 'weather' in st.session_state:
    weather = st.session_state.weather
if 'special_event' in st.session_state:
    special_event = st.session_state.special_event
if 'avg_temp_c' in st.session_state:
    avg_temp_c = st.session_state.avg_temp_c
if 'menu_type' in st.session_state:
    menu_type = st.session_state.menu_type
if 'time_of_day' in st.session_state:
    time_of_day = st.session_state.time_of_day
if 'table_size' in st.session_state:
    table_size = st.session_state.table_size
if 'reservation' in st.session_state:
    reservation = st.session_state.reservation
if 'cuisine_type' in st.session_state:
    cuisine_type = st.session_state.cuisine_type

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📈 Revenue Prediction")
    
    # Prepare input data
    input_data = pd.DataFrame({
        'customers': [customers],
        'day_of_week': [day_of_week],
        'is_weekend': [is_weekend],
        'offer': [offer],
        'online_orders': [online_orders],
        'weather': [weather],
        'special_event': [special_event],
        'avg_temp_c': [avg_temp_c],
        'menu_type': [menu_type],
        'time_of_day': [time_of_day],
        'table_size': [table_size],
        'reservation': [reservation],
        'cuisine_type': [cuisine_type]
    })
    
    # Display input summary
    st.markdown("### Input Summary")
    input_summary = pd.DataFrame({
        'Feature': ['Date', 'Day of Week', 'Customers', 'Online Orders', 
                   'Weather', 'Special Event', 'Temperature (°C)', 'Offer', 'Is Weekend',
                   'Menu Type', 'Time of Day', 'Table Size', 'Reservation', 'Cuisine Type'],
        'Value': [selected_date.strftime('%Y-%m-%d'), day_of_week, customers, online_orders,
                 weather, special_event, f"{avg_temp_c}°C", "Yes" if offer == 1 else "No", 
                 "Yes" if is_weekend == 1 else "No", menu_type, time_of_day, table_size,
                 "Yes" if reservation == 1 else "No", cuisine_type]
    })
    st.dataframe(input_summary, use_container_width=True, hide_index=True)
    
    # Make prediction
    try:
        # Preprocess input
        from src.data_pipeline import preprocess_data
        X_processed, _, _ = preprocess_data(input_data, pipeline=pipeline, fit=False)
        
        # Predict
        prediction = model.predict(X_processed)[0]
        
        # Calculate prediction interval (approximate using model's standard deviation of residuals)
        # For simplicity, we'll use a fixed percentage (10%) as uncertainty
        # In production, you'd calculate this from validation residuals
        std_error = prediction * 0.1  # 10% of prediction as approximate std error
        lower_bound = max(0, prediction - 1.96 * std_error)  # 95% CI
        upper_bound = prediction + 1.96 * std_error
        
        # Display prediction
        st.markdown("---")
        st.markdown('<div class="prediction-box">', unsafe_allow_html=True)
        st.markdown("### 🎯 Predicted Revenue")
        st.markdown(f'<p class="metric-value">₹{prediction:,.2f}</p>', unsafe_allow_html=True)
        st.markdown(f"**95% Prediction Interval:** ₹{lower_bound:,.2f} - ₹{upper_bound:,.2f}")
        st.markdown('</div>', unsafe_allow_html=True)
        
    except Exception as e:
        st.error(f"Error making prediction: {str(e)}")
        st.stop()

with col2:
    st.subheader("📊 Key Insights")
    
    # Feature importance (if available)
    if hasattr(model, 'feature_importances_'):
        st.markdown("### Top Features")
        feature_importance = pd.DataFrame({
            'Feature': [f'Feature {i+1}' for i in range(len(model.feature_importances_))],
            'Importance': model.feature_importances_
        }).sort_values('Importance', ascending=False).head(5)
        
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.barh(range(len(feature_importance)), feature_importance['Importance'].values)
        ax.set_yticks(range(len(feature_importance)))
        ax.set_yticklabels(feature_importance['Feature'].values)
        ax.set_xlabel('Importance')
        ax.set_title('Top 5 Feature Importances')
        ax.invert_yaxis()
        plt.tight_layout()
        st.pyplot(fig)
    
    # Revenue drivers
    st.markdown("### Revenue Drivers")
    drivers = []
    if is_weekend == 1:
        drivers.append("✅ Weekend (higher revenue)")
    if special_event != 'None':
        drivers.append(f"✅ Special Event: {special_event}")
    if weather == 'Sunny':
        drivers.append("✅ Sunny Weather")
    if offer == 1:
        drivers.append("⚠️ Offer (may reduce per-customer revenue)")
    if customers > 200:
        drivers.append("✅ High Customer Count")
    
    if drivers:
        for driver in drivers:
            st.markdown(f"- {driver}")
    else:
        st.info("No major revenue drivers identified for this scenario.")

# Visualizations section
st.markdown("---")
st.subheader("📉 Visualizations")

col3, col4 = st.columns(2)

with col3:
    st.markdown("### Historical Revenue Sample")
    
    # Load historical data if available
    try:
        historical_df = pd.read_csv('data/restaurant_revenue.csv')
        historical_df['date'] = pd.to_datetime(historical_df['date'])
        
        # Sample last 30 days
        sample_df = historical_df.tail(30).copy()
        
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(sample_df['date'], sample_df['revenue'], marker='o', linewidth=2, markersize=4)
        ax.axhline(y=prediction, color='r', linestyle='--', label=f'Predicted: ₹{prediction:,.0f}')
        ax.set_xlabel('Date')
        ax.set_ylabel('Revenue (₹)')
        ax.set_title('Historical Revenue (Last 30 Days) vs Prediction')
        ax.legend()
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        st.pyplot(fig)
    except:
        st.info("Historical data not available for comparison.")

with col4:
    st.markdown("### Feature Contribution")
    
    # Create a simple contribution chart
    contributions = {
        'Customers': customers * 600,  # Rough estimate
        'Weekend': 20000 if is_weekend else 0,
        'Event': 30000 if special_event != 'None' else 0,
        'Weather': 10000 if weather == 'Sunny' else -5000 if weather == 'Rainy' else 0,
        'Offer': -10000 if offer == 1 else 0
    }
    
    # Normalize to prediction
    total_base = sum(contributions.values())
    if total_base > 0:
        contributions = {k: (v / total_base) * prediction for k, v in contributions.items()}
    
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = ['green' if v > 0 else 'red' for v in contributions.values()]
    ax.barh(range(len(contributions)), list(contributions.values()), color=colors, alpha=0.7)
    ax.set_yticks(range(len(contributions)))
    ax.set_yticklabels(list(contributions.keys()))
    ax.set_xlabel('Contribution (₹)')
    ax.set_title('Estimated Feature Contributions')
    ax.invert_yaxis()
    plt.tight_layout()
    st.pyplot(fig)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>SmartServe - Restaurant Revenue Prediction System</p>
        <p>Built with ❤️ using Streamlit, scikit-learn, and XGBoost</p>
    </div>
    """,
    unsafe_allow_html=True
)

