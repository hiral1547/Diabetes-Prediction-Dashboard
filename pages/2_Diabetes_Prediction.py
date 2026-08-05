import streamlit as st
import numpy as np
import joblib
import plotly.graph_objects as go
import os

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="wide"
)

# ==========================================================
# LOAD MODEL
# ==========================================================

MODEL_PATH = "models/best_model.pkl"
SCALER_PATH = "models/scaler.pkl"

if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH):
    st.error(
        "❌ Model files not found.\n\n"
        "Please run train_models.py first."
    )
    st.stop()

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

# ==========================================================
# TITLE
# ==========================================================

st.title("🩺 Diabetes Prediction")

st.write(
    "Enter the patient's clinical information and click "
    "**Predict Diabetes**."
)

st.divider()

# ==========================================================
# INPUT FORM
# ==========================================================

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        pregnancies = st.slider(
            "Pregnancies",
            0,
            20,
            1
        )

        glucose = st.slider(
            "Glucose",
            0,
            250,
            120
        )

        blood_pressure = st.slider(
            "Blood Pressure",
            0,
            140,
            70
        )

        skin = st.slider(
            "Skin Thickness",
            0,
            100,
            20
        )

    with col2:

        insulin = st.slider(
            "Insulin",
            0,
            900,
            79
        )

        bmi = st.slider(
            "BMI",
            10.0,
            70.0,
            25.0
        )

        pedigree = st.slider(
            "Diabetes Pedigree Function",
            0.0,
            3.0,
            0.47
        )

        age = st.slider(
            "Age",
            18,
            100,
            35
        )

    submit = st.form_submit_button(
        "🔍 Predict Diabetes",
        use_container_width=True
    )

# ==========================================================
# PREDICTION
# ==========================================================

if submit:

    patient = np.array([[
        pregnancies,
        glucose,
        blood_pressure,
        skin,
        insulin,
        bmi,
        pedigree,
        age
    ]])

    patient_scaled = scaler.transform(patient)

    prediction = model.predict(patient_scaled)[0]

    probability = model.predict_proba(patient_scaled)[0][1]

    confidence = max(model.predict_proba(patient_scaled)[0])

    st.divider()

    st.header("Prediction Result")

    if prediction == 1:

        st.error("🔴 High Risk of Diabetes")

    else:

        st.success("🟢 Low Risk of Diabetes")

    # ======================================
    # METRICS
    # ======================================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Risk Probability",
        f"{probability*100:.2f}%"
    )

    col2.metric(
        "Confidence",
        f"{confidence*100:.2f}%"
    )

    if probability < 0.30:
        risk = "Low"

    elif probability < 0.70:
        risk = "Moderate"

    else:
        risk = "High"

    col3.metric(
        "Risk Level",
        risk
    )

    st.divider()

    # ======================================
    # GAUGE CHART
    # ======================================

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=probability*100,

        title={"text":"Diabetes Risk (%)"},

        gauge={

            "axis":{
                "range":[0,100]
            },

            "bar":{
                "color":"darkblue"
            },

            "steps":[

                {
                    "range":[0,30],
                    "color":"green"
                },

                {
                    "range":[30,70],
                    "color":"gold"
                },

                {
                    "range":[70,100],
                    "color":"red"
                }

            ]

        }

    ))

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ======================================
    # PATIENT SUMMARY
    # ======================================

    st.subheader("Patient Summary")

    summary = {
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "Blood Pressure": blood_pressure,
        "Skin Thickness": skin,
        "Insulin": insulin,
        "BMI": bmi,
        "Diabetes Pedigree": pedigree,
        "Age": age
    }

    st.table(summary)

    st.divider()

    # ======================================
    # RECOMMENDATIONS
    # ======================================

    st.subheader("General Health Recommendations")

    if prediction == 1:

        st.warning("""

• Consult a healthcare professional.

• Monitor blood glucose regularly.

• Maintain a healthy body weight.

• Follow a balanced diet.

• Engage in regular physical activity.

• Schedule periodic medical check-ups.

""")

    else:

        st.success("""

• Continue your healthy lifestyle.

• Exercise regularly.

• Maintain a balanced diet.

• Stay physically active.

• Continue routine health check-ups.

""")

    st.divider()

    # ======================================
    # DISCLAIMER
    # ======================================

    st.info("""

### Medical Disclaimer

This application is developed for educational,
research, and demonstration purposes only.

It should NOT be used as a substitute for
professional medical diagnosis or treatment.

Always consult a qualified healthcare professional.

""")