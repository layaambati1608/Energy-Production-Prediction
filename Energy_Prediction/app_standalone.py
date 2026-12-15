import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Energy Predictor", page_icon="⚡", layout="wide")

# Train model on the fly
@st.cache_resource
def train_and_get_model():
    # Generate training data
    np.random.seed(42)
    n = 2000
    
    sources = ['Solar', 'Wind', 'Hydro', 'Thermal', 'Nuclear']
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    seasons = ['Winter', 'Spring', 'Summer', 'Fall']
    
    data = []
    for _ in range(n):
        start = np.random.randint(0, 24)
        end = min(start + np.random.randint(1, 5), 24)
        source = np.random.choice(sources)
        
        if source == 'Solar':
            prod = 500 * max(0, np.sin(np.pi * (start - 6) / 12)) if 6 <= start <= 18 else 50
        elif source == 'Wind':
            prod = 400 * (1 - abs(start - 12) / 12)
        else:
            prod = 500
            
        prod += np.random.normal(0, 50)
        prod = max(0, prod)
        
        data.append({
            'Start_Hour': start, 'End_Hour': end, 'Day_of_Year': np.random.randint(1, 366),
            'Source': source, 'Day_Name': np.random.choice(days),
            'Month_Name': np.random.choice(months), 'Season': np.random.choice(seasons),
            'Production': prod
        })
    
    df = pd.DataFrame(data)
    
    # Encode
    encoders = {}
    for col in ['Source', 'Day_Name', 'Month_Name', 'Season']:
        le = LabelEncoder()
        df[col+'_enc'] = le.fit_transform(df[col])
        encoders[col] = le
    
    # Train
    X = df[['Start_Hour', 'End_Hour', 'Day_of_Year', 'Source_enc', 'Day_Name_enc', 'Month_Name_enc', 'Season_enc']]
    y = df['Production']
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    model = LinearRegression()
    model.fit(X_scaled, y)
    
    return model, scaler, encoders

st.markdown("""
<style>
    .main {background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);}
    .stButton>button {background: linear-gradient(45deg, #00b09b, #96c93d); color: white; border: none; padding: 10px 30px;}
    .prediction {background: linear-gradient(135deg, #00b09b, #96c93d); padding: 30px; border-radius: 20px; text-align: center;}
</style>
""", unsafe_allow_html=True)

st.title("⚡ Energy Production Predictor")
st.markdown("---")

# Train model
with st.spinner("Loading AI Model..."):
    model, scaler, encoders = train_and_get_model()

st.success("✅ Model Ready!")

col1, col2 = st.columns(2)

with col1:
    start = st.slider("Start Hour", 0, 23, 8)
    end = st.slider("End Hour", 1, 24, 17)
    date = st.date_input("Date", datetime.now())
    source = st.selectbox("Energy Source", ["Solar", "Wind", "Hydro", "Thermal", "Nuclear"])

with col2:
    if st.button("🔮 Predict Production", use_container_width=True):
        day_name = date.strftime("%A")
        month_name = date.strftime("%B")
        
        month = date.month
        if month in [12,1,2]: season = "Winter"
        elif month in [3,4,5]: season = "Spring"
        elif month in [6,7,8]: season = "Summer"
        else: season = "Fall"
        
        features = np.array([[
            start, end, date.timetuple().tm_yday,
            encoders['Source'].transform([source])[0],
            encoders['Day_Name'].transform([day_name])[0],
            encoders['Month_Name'].transform([month_name])[0],
            encoders['Season'].transform([season])[0]
        ]])
        
        pred = model.predict(scaler.transform(features))[0]
        
        st.markdown(f"""
        <div class="prediction">
            <h2>Predicted Production</h2>
            <h1 style="font-size: 60px;">{pred:.0f} MW</h1>
        </div>
        """, unsafe_allow_html=True)

# Visualization
st.markdown("---")
st.subheader("📊 Production Patterns")

hours = list(range(24))
sources_list = ['Solar', 'Wind', 'Hydro', 'Thermal', 'Nuclear']
viz_data = []

for hour in hours:
    for src in sources_list:
        if src == 'Solar':
            prod = 500 * max(0, np.sin(np.pi * (hour - 6) / 12)) if 6 <= hour <= 18 else 50
        elif src == 'Wind':
            prod = 400 * (1 - abs(hour - 12) / 12)
        else:
            prod = 450
        viz_data.append({'Hour': hour, 'Source': src, 'Production': prod})

df_viz = pd.DataFrame(viz_data)
fig = px.line(df_viz, x='Hour', y='Production', color='Source', title="Hourly Production Patterns")
fig.update_layout(height=400)
st.plotly_chart(fig, use_container_width=True)**To,**
The Examination Department / Concerned Authority
Yashwantrao Chavan Maharashtra Open University (YCMOU)

**Subject: Request for Review of Examination Result and Complete Photocopy of Answer Sheet**

Respected Sir/Madam,

I, **Shobha Gopal Ambati**, a student of **Yashwantrao Chavan Maharashtra Open University (YCMOU)**, am writing to formally raise a concern regarding my examination result for **[Subject Name / Subject Code]**.

I appeared for the examination and **completed the entire question paper to the best of my knowledge**. However, when the result was declared, I was surprised to find that I had been marked as **Failed**.

Following the declaration of the result, I applied for a **photocopy of my answer sheet** and also submitted my answer sheet for **re-evaluation**. However, after the re-evaluation process, the result is still showing **“No Change.”**

I would like to bring another important concern to your attention. During the examination, I had written the complete paper, consisting of approximately **14 pages of answers**. However, the photocopies of the answer sheet that I received contain only **7 pages**. Therefore, I am concerned that the photocopy provided to me may not be the complete answer sheet that I submitted during the examination.

I kindly request the university to **verify this matter and provide me with a complete photocopy/scan of my original answer sheet, including all the pages that I had written and submitted during the examination**. I would also request the concerned authority to verify whether all the pages of my answer sheet were properly received, evaluated, and considered while calculating my marks.

For reference and verification, I am **attaching images of the photocopies of the answer sheet that I received** along with this letter.

I sincerely request the university to look into this matter, verify my original answer sheet and evaluation records, and provide an appropriate clarification regarding the missing pages and my examination result.

I would be grateful for your assistance and request you to kindly resolve this matter at the earliest.

Thank you for your time and consideration.

Yours faithfully,

**Shobha Gopal Ambati**
Student, YCMOU
**Enrollment/Roll No.:** [Enter Number]
**Course:** [Course Name]
**Semester/Year:** [Semester/Year]
**Subject:** [Subject Name]
**Examination:** [Exam Name/Month & Year]
**Contact No.:** [Phone Number]
**Email ID:** [Email Address]

**Enclosure:** Images/photocopies of the answer sheet received from the university.
