"""
Utility functions for the Disease Tracking Dashboard
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import config

def format_number(num):
    """Format large numbers with K, M, B suffixes"""
    if num >= 1_000_000_000:
        return f"{num / 1_000_000_000:.2f}B"
    elif num >= 1_000_000:
        return f"{num / 1_000_000:.2f}M"
    elif num >= 1_000:
        return f"{num / 1_000:.2f}K"
    else:
        return f"{num:.0f}"

def calculate_prevalence_rate(cases, population):
    """Calculate disease prevalence rate per 100,000 population"""
    if population == 0:
        return 0
    return (cases / population) * 100000

def get_country_name(country_code):
    """Get country name from ISO3 code"""
    return config.AFRICAN_COUNTRIES.get(country_code, country_code)

def get_country_code(country_name):
    """Get ISO3 code from country name"""
    for code, name in config.AFRICAN_COUNTRIES.items():
        if name.lower() == country_name.lower():
            return code
    return None

def generate_time_series(start_date, end_date, frequency='D'):
    """Generate time series dates"""
    return pd.date_range(start=start_date, end=end_date, freq=frequency)

def calculate_growth_rate(current, previous):
    """Calculate percentage growth rate"""
    if previous == 0:
        return 0
    return ((current - previous) / previous) * 100

def get_trend_indicator(values):
    """Determine trend from list of values (increasing, decreasing, stable)"""
    if len(values) < 2:
        return "Stable"
    
    recent = values[-3:] if len(values) >= 3 else values
    avg_change = np.mean(np.diff(recent))
    
    if avg_change > 0.1:
        return "Increasing"
    elif avg_change < -0.1:
        return "Decreasing"
    else:
        return "Stable"

def generate_demographic_data(total_cases, country_code):
    """Generate realistic demographic distribution based on country"""
    # Age distribution (varies by disease and region)
    age_distribution = {
        '0-5': np.random.uniform(0.25, 0.40),     # Children
        '6-17': np.random.uniform(0.15, 0.25),    # Youth
        '18-45': np.random.uniform(0.25, 0.35),   # Adults
        '46-65': np.random.uniform(0.10, 0.15),   # Middle-aged
        '65+': np.random.uniform(0.05, 0.10)      # Elderly
    }
    
    # Normalize to sum to 1
    total = sum(age_distribution.values())
    age_distribution = {k: v/total for k, v in age_distribution.items()}
    
    # Convert to actual numbers
    age_cases = {k: int(v * total_cases) for k, v in age_distribution.items()}
    
    # Family size (average)
    avg_family_size = round(np.random.uniform(4.5, 6.5), 1)
    
    # Pregnancy-related cases (for reproductive age females, ~50% of 18-45 age group)
    pregnancy_affected = int(age_cases['18-45'] * 0.5 * np.random.uniform(0.05, 0.15))
    
    return {
        'age_groups': age_cases,
        'avg_family_size': avg_family_size,
        'pregnancy_affected': pregnancy_affected
    }

def create_custom_css():
    """Generate custom CSS for beautiful Streamlit styling"""
    return """
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main container */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2c3e50 0%, #34495e 100%);
        color: white;
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    /* Headers */
    h1 {
        color: white;
        font-weight: 700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        margin-bottom: 1rem;
    }
    
    h2, h3 {
        color: white;
        font-weight: 600;
        margin-top: 1.5rem;
    }
    
    /* Cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 1rem 0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 12px rgba(0,0,0,0.2);
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: transform 0.2s ease;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
    }
    
    /* Select boxes */
    .stSelectbox > div > div {
        background: white;
        border-radius: 8px;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
    }
    
    /* Info boxes */
    .stAlert {
        border-radius: 12px;
        border-left: 4px solid #4CAF50;
    }
    
    /* Plotly charts */
    .js-plotly-plot {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .element-container {
        animation: fadeIn 0.5s ease-in-out;
    }
    </style>
    """

def get_emoji_for_disease(disease_name):
    """Get relevant emoji for disease visualization"""
    emoji_map = {
        'Malaria': '🦟',
        'HIV/AIDS': '🎗️',
        'Tuberculosis': '🫁',
        'COVID-19': '😷',
        'Cholera': '💧',
        'Ebola': '🦠'
    }
    return emoji_map.get(disease_name, '🏥')
