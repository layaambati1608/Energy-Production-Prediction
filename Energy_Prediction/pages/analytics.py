# pages/analytics.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta

def show_analytics():
    st.markdown("""
    <h1 class="gradient-text" style="text-align: center;">📈 Analytics Dashboard</h1>
    <p style="text-align: center; color: #e0e0e0;">Comprehensive insights into energy production patterns</p>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Generate sample analytics data
    np.random.seed(42)
    hours = list(range(24))
    sources = ['Solar', 'Wind', 'Hydro', 'Thermal', 'Nuclear']
    seasons = ['Winter', 'Spring', 'Summer', 'Fall']
    
    # Production by hour heatmap data
    heatmap_data = []
    for hour in hours:
        for source in sources:
            if source == 'Solar':
                production = 500 * np.sin(np.pi * (hour - 6) / 12) if 6 <= hour <= 18 else 50
            elif source == 'Wind':
                production = 400 * (1 - abs(hour - 12) / 12)
            else:
                production = 450 + np.random.normal(0, 50)
            heatmap_data.append({
                'Hour': hour,
                'Source': source,
                'Production': max(0, production + np.random.normal(0, 30))
            })
    
    df_heatmap = pd.DataFrame(heatmap_data)
    
    # 1. Production Heatmap
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("🌡️ Production Heatmap by Hour and Source")
    
    fig_heatmap = px.density_heatmap(
        df_heatmap, x='Hour', y='Source', z='Production',
        color_continuous_scale='Viridis',
        title='Energy Production Intensity (MW)'
    )
    fig_heatmap.update_layout(
        plot_bgcolor='rgba(26, 31, 62, 0.8)',
        paper_bgcolor='rgba(26, 31, 62, 0)',
        font_color='white',
        height=400
    )
    st.plotly_chart(fig_heatmap, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 2. Line charts for hourly patterns
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("📊 Hourly Production Patterns")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Solar and Wind comparison
        solar_data = df_heatmap[df_heatmap['Source'] == 'Solar'].groupby('Hour')['Production'].mean()
        wind_data = df_heatmap[df_heatmap['Source'] == 'Wind'].groupby('Hour')['Production'].mean()
        
        fig_compare = go.Figure()
        fig_compare.add_trace(go.Scatter(x=solar_data.index, y=solar_data.values, 
                                         name='Solar', line=dict(color='#ffd700', width=3)))
        fig_compare.add_trace(go.Scatter(x=wind_data.index, y=wind_data.values, 
                                         name='Wind', line=dict(color='#00b4d8', width=3)))
        fig_compare.update_layout(
            title='Solar vs Wind Production',
            xaxis_title='Hour of Day',
            yaxis_title='Production (MW)',
            plot_bgcolor='rgba(26, 31, 62, 0.8)',
            paper_bgcolor='rgba(26, 31, 62, 0)',
            font_color='white',
            height=400
        )
        st.plotly_chart(fig_compare, use_container_width=True)
    
    with col2:
        # Seasonal patterns
        seasonal_data = []
        for season in seasons:
            for hour in hours:
                factor = 1.0
                if season == 'Summer':
                    factor = 1.2
                elif season == 'Winter':
                    factor = 0.7
                elif season == 'Spring':
                    factor = 0.9
                elif season == 'Fall':
                    factor = 0.8
                
                production = 400 * factor + np.sin(np.pi * hour / 12) * 100
                seasonal_data.append({'Season': season, 'Hour': hour, 'Production': production})
        
        df_seasonal = pd.DataFrame(seasonal_data)
        
        fig_seasonal = px.line(df_seasonal, x='Hour', y='Production', color='Season',
                               title='Seasonal Production Patterns',
                               line_shape='spline')
        fig_seasonal.update_layout(
            plot_bgcolor='rgba(26, 31, 62, 0.8)',
            paper_bgcolor='rgba(26, 31, 62, 0)',
            font_color='white',
            height=400
        )
        st.plotly_chart(fig_seasonal, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 3. Source Distribution
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("🥧 Energy Source Distribution")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Pie chart
        source_avg = df_heatmap.groupby('Source')['Production'].mean().reset_index()
        fig_pie = px.pie(source_avg, values='Production', names='Source',
                         title='Average Production by Source',
                         color_discrete_sequence=px.colors.qualitative.Set3)
        fig_pie.update_layout(
            plot_bgcolor='rgba(26, 31, 62, 0.8)',
            paper_bgcolor='rgba(26, 31, 62, 0)',
            font_color='white',
            height=400
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Bar chart comparison
        fig_bar = px.bar(source_avg, x='Source', y='Production',
                         title='Production Comparison by Source',
                         color='Source',
                         color_discrete_sequence=px.colors.qualitative.Set3)
        fig_bar.update_layout(
            plot_bgcolor='rgba(26, 31, 62, 0.8)',
            paper_bgcolor='rgba(26, 31, 62, 0)',
            font_color='white',
            height=400
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 4. Performance Metrics
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("📊 Key Performance Indicators")
    
    col1, col2, col3, col4 = st.columns(4)
    
    metrics = {
        'Peak Production': '785 MW',
        'Average Production': '452 MW',
        'Optimal Hour': '14:00',
        'Best Source': 'Solar'
    }
    
    with col1:
        st.metric("⚡ Peak Production", "785 MW", "12%")
    with col2:
        st.metric("📈 Average Production", "452 MW", "5%")
    with col3:
        st.metric("⏰ Optimal Hour", "14:00", "Peak Time")
    with col4:
        st.metric("🏆 Best Source", "Solar", "Most Efficient")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 5. Trend Analysis
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("📈 Production Trend Analysis")
    
    # Generate time series data
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    production_trend = []
    
    for date in dates:
        month = date.month
        if month in [6, 7, 8]:  # Summer
            base = 550
        elif month in [12, 1, 2]:  # Winter
            base = 350
        else:
            base = 450
        
        daily_prod = base + np.random.normal(0, 50)
        production_trend.append(daily_prod)
    
    df_trend = pd.DataFrame({'Date': dates, 'Production': production_trend})
    
    fig_trend = px.line(df_trend, x='Date', y='Production',
                        title='Yearly Production Trend',
                        line_shape='spline')
    fig_trend.update_layout(
        plot_bgcolor='rgba(26, 31, 62, 0.8)',
        paper_bgcolor='rgba(26, 31, 62, 0)',
        font_color='white',
        height=400,
        hovermode='x unified'
    )
    
    # Add moving average
    df_trend['MA_30'] = df_trend['Production'].rolling(window=30).mean()
    fig_trend.add_trace(go.Scatter(x=df_trend['Date'], y=df_trend['MA_30'],
                                   name='30-Day Moving Average',
                                   line=dict(color='#00ff88', width=2, dash='dash')))
    
    st.plotly_chart(fig_trend, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Download report button
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📥 Download Analytics Report", use_container_width=True):
            st.success("Report generated successfully!")