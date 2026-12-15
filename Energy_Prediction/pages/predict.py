# pages/predict.py
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, time
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def show_predict(model_objects):
    st.markdown("""
    <h1 class="gradient-text" style="text-align: center;">📊 Energy Production Predictor</h1>
    <p style="text-align: center; color: #e0e0e0;">Enter the parameters below to get accurate energy production forecasts</p>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Two column layout
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.subheader("⚙️ Input Parameters")
        
        # Time inputs
        start_hour = st.slider("Start Hour", 0, 23, 8, 1)
        end_hour = st.slider("End Hour", 1, 24, 17, 1)
        
        if end_hour <= start_hour:
            st.warning("⚠️ End hour must be greater than start hour")
        
        # Date inputs
        date = st.date_input("Select Date", datetime.now())
        day_of_year = date.timetuple().tm_yday
        
        # Categorical inputs
        source = st.selectbox(
            "Energy Source",
            ["Solar", "Wind", "Hydro", "Thermal", "Nuclear"],
            help="Different sources have different production patterns"
        )
        
        day_name = date.strftime("%A")
        month_name = date.strftime("%B")
        
        # Season determination
        month = date.month
        if month in [12, 1, 2]:
            season = "Winter"
        elif month in [3, 4, 5]:
            season = "Spring"
        elif month in [6, 7, 8]:
            season = "Summer"
        else:
            season = "Fall"
        
        # Display selected info
        st.info(f"""
        **Selected Information:**
        - Day: {day_name}
        - Month: {month_name}
        - Season: {season}
        - Day of Year: {day_of_year}
        """)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Prediction section
    with col2:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.subheader("🎯 Prediction Result")
        
        if st.button("🔮 Predict Production", use_container_width=True):
            # Prepare features
            source_encoded = model_objects['label_encoders']['Source'].transform([source])[0]
            day_encoded = model_objects['label_encoders']['Day_Name'].transform([day_name])[0]
            month_encoded = model_objects['label_encoders']['Month_Name'].transform([month_name])[0]
            season_encoded = model_objects['label_encoders']['Season'].transform([season])[0]
            
            # Create feature array
            features = np.array([[
                start_hour, end_hour, day_of_year,
                source_encoded, day_encoded, month_encoded, season_encoded
            ]])
            
            # Scale features
            features_scaled = model_objects['scaler'].transform(features)
            
            # Make prediction
            prediction = model_objects['model'].predict(features_scaled)[0]
            
            # Display prediction
            st.markdown(f"""
            <div style="text-align: center; padding: 30px;">
                <h3>Predicted Energy Production</h3>
                <h1 style="font-size: 4em; color: #00ff88;">{prediction:.0f} MW</h1>
                <p style="color: #00b4d8;">± {model_objects['model_performance']['mae']:.0f} MW margin of error</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Confidence meter
            confidence = model_objects['model_performance']['r2'] * 100
            st.markdown(f"""
            <div style="margin-top: 20px;">
                <p>Model Confidence: {confidence:.1f}%</p>
                <div style="background: #1a1f3e; border-radius: 10px; height: 10px;">
                    <div style="background: linear-gradient(90deg, #00ff88, #00b4d8); 
                                width: {confidence}%; height: 10px; border-radius: 10px;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Additional insights
            st.markdown("---")
            st.subheader("📈 Production Insights")
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric("R² Score", f"{model_objects['model_performance']['r2']:.2%}")
            with col_b:
                st.metric("RMSE", f"{model_objects['model_performance']['rmse']:.0f} MW")
            with col_c:
                st.metric("MAE", f"{model_objects['model_performance']['mae']:.0f} MW")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Information section
    st.markdown("---")
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("💡 How to Interpret Results")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        **🎯 High Production (>600 MW)**
        - Optimal conditions
        - Peak efficiency hours
        - Favorable weather
        """)
    with col2:
        st.markdown("""
        **⚡ Medium Production (300-600 MW)**
        - Normal operating conditions
        - Standard efficiency
        - Regular weather patterns
        """)
    with col3:
        st.markdown("""
        **🌙 Low Production (<300 MW)**
        - Suboptimal conditions
        - Off-peak hours
        - Weather constraints
        """)
    
    st.markdown('</div>', unsafe_allow_html=True)