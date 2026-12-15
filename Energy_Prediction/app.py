# app.py
import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import datetime
from PIL import Image
import base64

# Page configuration
st.set_page_config(
    page_title="Energy Production Predictor",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for advanced theming
def load_css():
    st.markdown("""
    <style>
    /* Main theme colors */
    :root {
        --primary: #00ff88;
        --secondary: #00b4d8;
        --dark-bg: #0a0e27;
        --card-bg: #1a1f3e;
        --text-light: #e0e0e0;
    }
    
    /* Gradient background */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #1a1f3e 100%);
    }
    
    /* Custom card styling */
    .custom-card {
        background: rgba(26, 31, 62, 0.8);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 25px;
        border: 1px solid rgba(0, 255, 136, 0.3);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        margin: 10px 0;
    }
    
    /* Glowing text effect */
    .glow-text {
        color: #00ff88;
        text-shadow: 0 0 10px rgba(0, 255, 136, 0.5);
        font-size: 2.5em;
        font-weight: bold;
    }
    
    /* Animated gradient text */
    .gradient-text {
        background: linear-gradient(45deg, #00ff88, #00b4d8, #0077b6);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        animation: gradient 3s ease infinite;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, rgba(0, 255, 136, 0.1), rgba(0, 180, 216, 0.1));
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        border: 1px solid rgba(0, 255, 136, 0.3);
        transition: transform 0.3s;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: rgba(10, 14, 39, 0.95);
        backdrop-filter: blur(10px);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(45deg, #00ff88, #00b4d8);
        color: #0a0e27;
        border: none;
        padding: 10px 30px;
        font-weight: bold;
        border-radius: 25px;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.5);
    }
    
    /* Number input styling */
    .stNumberInput > div > div > input {
        background: rgba(26, 31, 62, 0.8);
        border-color: #00ff88;
        color: white;
    }
    
    /* Select box styling */
    .stSelectbox > div > div {
        background: rgba(26, 31, 62, 0.8);
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# Load model
@st.cache_resource
def load_model():
    with open('energy_production_model.pkl', 'rb') as file:
        model_objects = pickle.load(file)
    return model_objects

# Navigation
def main():
    load_css()
    
    # Sidebar navigation
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 20px;">
            <h1 class="glow-text">⚡ EnergyAI</h1>
            <p style="color: #00b4d8;">Smart Energy Prediction System</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        page = st.radio(
            "Navigate",
            ["🏠 Home", "📊 Predict Production", "📈 Analytics Dashboard"],
            index=0
        )
        
        st.markdown("---")
        
        # Sidebar info
        with st.expander("ℹ️ About"):
            st.info("""
            **Energy Production Predictor** uses Linear Regression to forecast energy output based on various parameters.
            
            🎯 **Features:**
            - Real-time predictions
            - Historical analytics
            - Seasonal patterns
            - Source comparison
            """)
    
    # Page routing
    if page == "🏠 Home":
        from pages.home import show_home
        show_home()
    elif page == "📊 Predict Production":
        from pages.predict import show_predict
        show_predict(load_model())
    elif page == "📈 Analytics Dashboard":
        from pages.analytics import show_analytics
        show_analytics()

if __name__ == "__main__":
    main()