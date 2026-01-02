"""
Script to generate synthetic restaurant revenue dataset.
This script creates realistic restaurant data with correlations between features and revenue.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

def generate_restaurant_data(n_days=730):
    """
    Generate synthetic restaurant revenue data.
    
    Parameters:
    -----------
    n_days : int
        Number of days of data to generate (default: 730 for 2 years)
    
    Returns:
    --------
    pd.DataFrame
        DataFrame with restaurant revenue data
    """
    # Generate date range (2 years)
    start_date = datetime(2022, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(n_days)]
    
    # Day of week
    day_of_week = [date.strftime('%A') for date in dates]
    
    # Is weekend (Saturday=5, Sunday=6)
    is_weekend = [1 if date.weekday() >= 5 else 0 for date in dates]
    
    # Weather (correlated with season)
    day_of_year = [date.timetuple().tm_yday for date in dates]
    # More rainy days in monsoon season (June-September, days 152-273)
    weather_probs = []
    for doy in day_of_year:
        if 152 <= doy <= 273:  # Monsoon season
            weather_probs.append([0.3, 0.4, 0.3])  # Rainy, Cloudy, Sunny
        else:
            weather_probs.append([0.1, 0.3, 0.6])  # Rainy, Cloudy, Sunny
    
    weather = []
    for prob in weather_probs:
        weather.append(np.random.choice(['Rainy', 'Cloudy', 'Sunny'], p=prob))
    
    # Average temperature (seasonal pattern)
    avg_temp_c = []
    for doy in day_of_year:
        # Simulate seasonal temperature (peak in summer, low in winter)
        base_temp = 25 + 10 * np.sin(2 * np.pi * (doy - 80) / 365)
        temp = base_temp + np.random.normal(0, 3)
        avg_temp_c.append(max(15, min(45, temp)))  # Clamp between 15-45°C
    
    # Special events (more likely on weekends and holidays)
    special_event = []
    for i, date in enumerate(dates):
        # Higher probability on weekends
        if is_weekend[i]:
            event_probs = [0.5, 0.2, 0.15, 0.15]  # None, Festival, Sports, Holiday
        else:
            event_probs = [0.7, 0.1, 0.1, 0.1]
        
        # Some specific dates for holidays
        if date.month == 1 and date.day == 26:  # Republic Day
            special_event.append('Holiday')
        elif date.month == 8 and date.day == 15:  # Independence Day
            special_event.append('Holiday')
        elif date.month == 10 and date.day == 2:  # Gandhi Jayanti
            special_event.append('Holiday')
        else:
            special_event.append(np.random.choice(['None', 'Festival', 'Sports', 'Holiday'], p=event_probs))
    
    # Offers (more likely on weekdays to boost traffic)
    offer = [1 if np.random.random() < (0.3 if is_weekend[i] == 0 else 0.15) else 0 for i in range(n_days)]
    
    # Customers (base + effects from weekend, weather, events, offers)
    customers = []
    for i in range(n_days):
        base_customers = 150
        
        # Weekend effect
        weekend_boost = 80 if is_weekend[i] else 0
        
        # Weather effect
        if weather[i] == 'Sunny':
            weather_boost = 30
        elif weather[i] == 'Cloudy':
            weather_boost = 0
        else:  # Rainy
            weather_boost = -40
        
        # Event effect
        if special_event[i] == 'Festival':
            event_boost = 100
        elif special_event[i] == 'Sports':
            event_boost = 60
        elif special_event[i] == 'Holiday':
            event_boost = 50
        else:
            event_boost = 0
        
        # Offer effect
        offer_boost = 40 if offer[i] == 1 else 0
        
        # Temperature effect (optimal around 25-30°C)
        temp_effect = -abs(avg_temp_c[i] - 27.5) * 2
        
        # Calculate customers with noise
        expected_customers = base_customers + weekend_boost + weather_boost + event_boost + offer_boost + temp_effect
        expected_customers = max(20, min(500, expected_customers))  # Clamp between 20-500
        customers.append(int(np.random.normal(expected_customers, 20)))
        customers[-1] = max(0, min(500, customers[-1]))  # Final clamp
    
    # Online orders (correlated with customers, but with some variation)
    online_orders = []
    for i, cust in enumerate(customers):
        # Online orders are typically 20-40% of total customers
        online_ratio = np.random.uniform(0.2, 0.4)
        online_orders.append(int(cust * online_ratio + np.random.normal(0, 5)))
        online_orders[-1] = max(0, online_orders[-1])
    
    # Time of day (correlated with day of week and weekend)
    time_of_day = []
    for i in range(n_days):
        if is_weekend[i]:
            # Weekends: more lunch and dinner
            probs = [0.2, 0.4, 0.4]  # Breakfast, Lunch, Dinner
        else:
            # Weekdays: more lunch
            probs = [0.3, 0.5, 0.2]
        time_of_day.append(np.random.choice(['Breakfast', 'Lunch', 'Dinner'], p=probs))
    
    # Menu type (correlated with time of day)
    menu_type = []
    for i, time in enumerate(time_of_day):
        if time == 'Breakfast':
            menu_type.append(np.random.choice(['Starter', 'Main Course', 'Beverage'], p=[0.2, 0.3, 0.5]))
        elif time == 'Lunch':
            menu_type.append(np.random.choice(['Starter', 'Main Course', 'Dessert', 'Beverage'], p=[0.3, 0.5, 0.1, 0.1]))
        else:  # Dinner
            menu_type.append(np.random.choice(['Starter', 'Main Course', 'Dessert', 'Beverage'], p=[0.25, 0.4, 0.2, 0.15]))
    
    # Table size (correlated with customers and weekend)
    table_size = []
    for i, cust in enumerate(customers):
        avg_table_size = cust / max(1, cust // 4)  # Average customers per table
        if avg_table_size <= 2:
            table_size.append('Small')
        elif avg_table_size <= 4:
            table_size.append('Medium')
        else:
            table_size.append('Large')
    
    # Reservation status (more reservations on weekends and special events)
    reservation = []
    for i in range(n_days):
        if is_weekend[i] or special_event[i] != 'None':
            reservation.append(1 if np.random.random() < 0.6 else 0)
        else:
            reservation.append(1 if np.random.random() < 0.3 else 0)
    
    # Cuisine type (varied distribution)
    cuisine_type = []
    for i in range(n_days):
        cuisine_type.append(np.random.choice(['Indian', 'Italian', 'Chinese', 'Continental'], 
                                            p=[0.4, 0.25, 0.2, 0.15]))
    
    # Revenue (target variable)
    # Base revenue per customer: ₹500-800 depending on various factors
    revenue = []
    for i in range(n_days):
        # Base revenue per customer
        base_revenue_per_customer = 600
        
        # Weekend premium (people spend more)
        if is_weekend[i]:
            revenue_per_customer = base_revenue_per_customer * 1.2
        else:
            revenue_per_customer = base_revenue_per_customer
        
        # Event premium
        if special_event[i] in ['Festival', 'Holiday']:
            revenue_per_customer *= 1.3
        elif special_event[i] == 'Sports':
            revenue_per_customer *= 1.15
        
        # Weather effect (bad weather = more indoor dining = higher per-customer spend)
        if weather[i] == 'Rainy':
            revenue_per_customer *= 1.1
        
        # Offer effect (reduces per-customer revenue but increases volume)
        if offer[i] == 1:
            revenue_per_customer *= 0.85  # Discount effect
        
        # Menu type effect (Main Course and Dessert have higher revenue per customer)
        if menu_type[i] == 'Main Course':
            revenue_per_customer *= 1.2
        elif menu_type[i] == 'Dessert':
            revenue_per_customer *= 1.15
        elif menu_type[i] == 'Starter':
            revenue_per_customer *= 0.9
        # Beverage has base revenue
        
        # Time of day effect (Dinner has highest revenue per customer)
        if time_of_day[i] == 'Dinner':
            revenue_per_customer *= 1.25
        elif time_of_day[i] == 'Lunch':
            revenue_per_customer *= 1.1
        # Breakfast has base revenue
        
        # Reservation effect (reservations tend to spend more)
        if reservation[i] == 1:
            revenue_per_customer *= 1.1
        
        # Cuisine type effect (Italian and Continental have higher prices)
        if cuisine_type[i] in ['Italian', 'Continental']:
            revenue_per_customer *= 1.15
        elif cuisine_type[i] == 'Chinese':
            revenue_per_customer *= 1.05
        # Indian has base revenue
        
        # Calculate total revenue
        total_revenue = customers[i] * revenue_per_customer
        
        # Add some noise
        total_revenue = total_revenue * np.random.uniform(0.9, 1.1)
        
        # Ensure positive
        revenue.append(max(10000, total_revenue))  # Minimum ₹10,000
    
    # Create DataFrame
    df = pd.DataFrame({
        'date': dates,
        'customers': customers,
        'day_of_week': day_of_week,
        'is_weekend': is_weekend,
        'offer': offer,
        'online_orders': online_orders,
        'weather': weather,
        'special_event': special_event,
        'avg_temp_c': [round(t, 1) for t in avg_temp_c],
        'menu_type': menu_type,
        'time_of_day': time_of_day,
        'table_size': table_size,
        'reservation': reservation,
        'cuisine_type': cuisine_type,
        'revenue': [round(r, 2) for r in revenue]
    })
    
    return df

if __name__ == '__main__':
    print("Generating synthetic restaurant revenue data...")
    df = generate_restaurant_data(n_days=730)
    
    # Save to CSV
    output_path = 'data/restaurant_revenue.csv'
    df.to_csv(output_path, index=False)
    print(f"Dataset saved to {output_path}")
    print(f"Shape: {df.shape}")
    print("\nFirst 10 rows:")
    print(df.head(10))
    print("\nSummary statistics:")
    print(df.describe())

