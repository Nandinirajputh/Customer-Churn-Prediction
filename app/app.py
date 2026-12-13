import streamlit as st
import pandas as pd
import joblib
import os

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# =========================
# LOAD MODEL & ENCODERS
# =========================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "churn_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "models", "encoders.pkl")

model = joblib.load(MODEL_PATH)
encoders = joblib.load(ENCODER_PATH)

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#EEF6FF,#FFFFFF);
}

.block-container{
padding-top:2rem;
padding-bottom:2rem;
max-width:1200px;
}

.hero{
background:linear-gradient(90deg,#2563EB,#1E40AF);
padding:30px;
border-radius:18px;
text-align:center;
color:white;
margin-bottom:30px;
box-shadow:0px 10px 20px rgba(0,0,0,.15);
}

.hero h1{
font-size:40px;
margin-bottom:10px;
}

.hero p{
font-size:18px;
opacity:.95;
}

.section-card{
background:white;
padding:22px;
border-radius:18px;
margin-bottom:25px;
box-shadow:0px 5px 15px rgba(0,0,0,.08);
}

div.stButton > button{
width:100%;
height:55px;
border:none;
border-radius:12px;
background:#2563EB;
color:white;
font-size:20px;
font-weight:bold;
transition:0.3s;
}

div.stButton > button:hover{
background:#1D4ED8;
transform:scale(1.01);
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown("""
<div class="hero">
<h1>📊 Customer Churn Prediction Dashboard</h1>
<p>
Predict whether a telecom customer is likely to leave the service using
Machine Learning.
</p>
</div>
""", unsafe_allow_html=True)

# Dashboard Metrics
m1, m2, m3 = st.columns(3)

with m1:
    st.metric("🤖 Model", "Logistic Regression")

with m2:
    st.metric("📂 Dataset", "7043 Records")

with m3:
    st.metric("🎯 Problem", "Binary Classification")

st.markdown("<br>", unsafe_allow_html=True)
# =====================================================
# CUSTOMER INFORMATION
# =====================================================

st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader("👤 Customer Information")

c1, c2, c3 = st.columns(3)

with c1:
    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    SeniorCitizen = st.selectbox(
        "Senior Citizen",
        ["No", "Yes"]
    )

with c2:
    Partner = st.selectbox(
        "Partner",
        ["No", "Yes"]
    )

    Dependents = st.selectbox(
        "Dependents",
        ["No", "Yes"]
    )

with c3:
    tenure = st.slider(
        "Tenure (Months)",
        0,
        72,
        12
    )

st.markdown("</div>", unsafe_allow_html=True)

# =====================================================
# INTERNET & SERVICES
# =====================================================

st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader("🌐 Internet & Services")

c1, c2, c3 = st.columns(3)

with c1:

    PhoneService = st.selectbox(
        "Phone Service",
        ["No", "Yes"]
    )

    MultipleLines = st.selectbox(
        "Multiple Lines",
        [
            "No",
            "Yes",
            "No phone service"
        ]
    )

    InternetService = st.selectbox(
        "Internet Service",
        [
            "DSL",
            "Fiber optic",
            "No"
        ]
    )

with c2:

    OnlineSecurity = st.selectbox(
        "Online Security",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

    OnlineBackup = st.selectbox(
        "Online Backup",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

    DeviceProtection = st.selectbox(
        "Device Protection",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

with c3:

    TechSupport = st.selectbox(
        "Tech Support",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

    StreamingTV = st.selectbox(
        "Streaming TV",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

    StreamingMovies = st.selectbox(
        "Streaming Movies",
        [
            "No",
            "Yes",
            "No internet service"
        ]
    )

st.markdown("</div>", unsafe_allow_html=True)

# =====================================================
# BILLING INFORMATION
# =====================================================

st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader("💳 Billing Information")

b1, b2 = st.columns(2)

with b1:

    Contract = st.selectbox(
        "Contract Type",
        [
            "Month-to-month",
            "One year",
            "Two year"
        ]
    )

    PaperlessBilling = st.selectbox(
        "Paperless Billing",
        [
            "No",
            "Yes"
        ]
    )

with b2:

    PaymentMethod = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

MonthlyCharges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=70.0
)

TotalCharges = st.number_input(
    "Total Charges",
    min_value=0.0,
    value=1000.0
)

st.markdown("</div>", unsafe_allow_html=True)
# ===============================
# CREATE INPUT DATAFRAME
# ===============================

input_data = pd.DataFrame({
    "gender":[gender],
    "SeniorCitizen":[1 if SeniorCitizen=="Yes" else 0],
    "Partner":[Partner],
    "Dependents":[Dependents],
    "tenure":[tenure],
    "PhoneService":[PhoneService],
    "MultipleLines":[MultipleLines],
    "InternetService":[InternetService],
    "OnlineSecurity":[OnlineSecurity],
    "OnlineBackup":[OnlineBackup],
    "DeviceProtection":[DeviceProtection],
    "TechSupport":[TechSupport],
    "StreamingTV":[StreamingTV],
    "StreamingMovies":[StreamingMovies],
    "Contract":[Contract],
    "PaperlessBilling":[PaperlessBilling],
    "PaymentMethod":[PaymentMethod],
    "MonthlyCharges":[MonthlyCharges],
    "TotalCharges":[TotalCharges]
})

# ===============================
# APPLY SAVED ENCODERS
# ===============================

for column in encoders:

    if column != "Churn":

        input_data[column] = encoders[column].transform(
            input_data[column]
        )

# ===============================
# PREDICT BUTTON
# ===============================

st.markdown("<br>", unsafe_allow_html=True)
if st.button("🔍 Predict Customer Churn"):

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    st.markdown("---")

    st.subheader("📈 Prediction Result")

    st.progress(float(probability))

    if prediction == 1:

        st.error(
            f"⚠️ Customer is likely to Churn\n\nProbability : {probability:.2%}"
        )

        st.markdown("### 💡 Retention Suggestions")

        st.info("""
• 📞 Contact the customer personally.

• 💰 Offer special discounts or cashback.

• 📅 Recommend a long-term contract.

• 🌐 Upgrade internet speed or services.

• 🎁 Provide loyalty rewards.

• 🎧 Offer priority customer support.
""")

    else:

        st.success(
            f"✅ Customer is likely to Stay\n\nProbability : {(1-probability):.2%}"
        )

        st.markdown("### 🎉 Recommendation")

        st.success("""
This customer has a **low churn risk**.

Continue providing excellent service, loyalty rewards,
and personalized offers to maintain customer satisfaction.
""")

st.markdown("---")

st.caption(
    "Developed using Streamlit • Logistic Regression • Customer Churn Prediction"
)
