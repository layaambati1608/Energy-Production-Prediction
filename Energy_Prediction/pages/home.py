# pages/home.py
import streamlit as st
import plotly.express as px
import pandas as pd
from datetime import datetime

def show_home():
    # Hero section
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 50px 20px;">
            <h1 class="gradient-text" style="font-size: 4em;">⚡ Future of Energy</h1>
            <p style="font-size: 1.2em; color: #e0e0e0; margin-top: 20px;">
                Predict, Analyze, and Optimize Energy Production with Advanced Machine Learning
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Stats section
    st.markdown("---")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h2>🎯 95%</h2>
            <p>Prediction Accuracy</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h2>⚡ 24/7</h2>
            <p>Real-time Monitoring</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h2>🌍 5+</h2>
            <p>Energy Sources</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h2>📊 100%</h2>
            <p>Data-Driven Insights</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Features section
    st.markdown("""
    <h2 class="gradient-text" style="text-align: center;">🚀 Key Features</h2>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    features = [
        ("🎯", "Accurate Predictions", "Linear Regression model trained on historical data for precise forecasts"),
        ("📊", "Real-time Analytics", "Visualize patterns and trends with interactive dashboards"),
        ("🔄", "Multiple Sources", "Support for Solar, Wind, Hydro, Thermal, and Nuclear energy"),
        ("📈", "Seasonal Analysis", "Understand production patterns across different seasons"),
        ("🎨", "Beautiful Interface", "Modern, responsive design with real-time updates"),
        ("🔮", "Future Forecasting", "Predict energy production for any given time period")
    ]
    
    for idx, (icon, title, desc) in enumerate(features):
        col = [col1, col2, col3][idx % 3]
        with col:
            st.markdown(f"""
            <div class="custom-card">
                <h2 style="font-size: 2em;">{icon}</h2>
                <h3>{title}</h3>
                <p style="color: #b0b0b0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # How it works
    st.markdown("""
    <h2 class="gradient-text" style="text-align: center;">🔧 How It Works</h2>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="text-align: center;">
            <h1>1️⃣</h1>
            <h3>Input Parameters</h3>
            <p>Enter time, date, and energy source details</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="text-align: center;">
            <h1>2️⃣</h1>
            <h3>AI Processing</h3>
            <p>Model analyzes patterns and correlations</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="text-align: center;">
            <h1>3️⃣</h1>
            <h3>Get Results</h3>
            <p>Receive instant production predictions</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Call to action
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 50px;">
        <h2 class="gradient-text">Ready to predict energy production?</h2>
        <p style="margin: 20px 0;">Start making data-driven decisions for better energy management</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Start Predicting Now", use_container_width=True):
            st.session_state.page = "📊 Predict Production"
            st.rerun()