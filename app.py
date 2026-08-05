import streamlit as st

# -------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------

st.set_page_config(
    page_title="Diabetes Prediction Dashboard",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------

st.markdown("""
<style>

.main-title{
    font-size:42px;
    font-weight:bold;
    color:#0E76A8;
}

.sub-title{
    font-size:22px;
    color:#555555;
}

.feature-box{
    background-color:#F5F7FA;
    padding:20px;
    border-radius:10px;
    border:1px solid #E0E0E0;
}

.footer{
    text-align:center;
    color:gray;
    font-size:14px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# TITLE
# -------------------------------------------------

st.markdown(
    '<p class="main-title">🩺 Explainable AI-Based Diabetes Prediction System</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">Healthcare Analytics using Machine Learning</p>',
    unsafe_allow_html=True
)

st.divider()

# -------------------------------------------------
# INTRODUCTION
# -------------------------------------------------

st.header("📌 Project Overview")

st.write("""
This dashboard predicts whether a patient is likely to have diabetes
using Machine Learning algorithms.

The project compares multiple classification models and automatically
selects the best-performing model for prediction.

The dashboard is developed for:

- Academic Research
- Teaching Demonstrations
- Machine Learning Portfolio
- Healthcare Analytics
""")

st.divider()

# -------------------------------------------------
# DASHBOARD STATISTICS
# -------------------------------------------------

st.header("📊 Project Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Patients", "768")

with col2:
    st.metric("Features", "8")

with col3:
    st.metric("Models Compared", "6")

with col4:
    st.metric("Prediction Type", "Binary")

st.divider()

# -------------------------------------------------
# FEATURES
# -------------------------------------------------

st.header("✨ Dashboard Features")

col1, col2 = st.columns(2)

with col1:

    st.success("✔ Compare Multiple Machine Learning Models")

    st.success("✔ Automatic Best Model Selection")

    st.success("✔ Diabetes Risk Prediction")

    st.success("✔ Probability Score")

with col2:

    st.success("✔ Interactive Dashboard")

    st.success("✔ Professional Visualizations")

    st.success("✔ Research-Oriented Workflow")

    st.success("✔ Ready for Explainable AI")

st.divider()

# -------------------------------------------------
# MACHINE LEARNING MODELS
# -------------------------------------------------

st.header("🤖 Machine Learning Models")

models = [
    "Logistic Regression",
    "Decision Tree",
    "Random Forest",
    "Support Vector Machine (SVM)",
    "K-Nearest Neighbors (KNN)",
    "XGBoost"
]

for model in models:
    st.write("•", model)

st.divider()

# -------------------------------------------------
# PROJECT WORKFLOW
# -------------------------------------------------

st.header("🔄 Project Workflow")

workflow = """
Patient Data

⬇

Data Preprocessing

⬇

Train Multiple Models

⬇

Compare Model Performance

⬇

Select Best Model

⬇

Predict Diabetes

⬇

Display Probability

⬇

(Next Version)

Explain Prediction using SHAP & LIME
"""

st.code(workflow)

st.divider()

# -------------------------------------------------
# HOW TO USE
# -------------------------------------------------

st.header("📝 How to Use")

st.write("""

1. Open **Model Comparison** page.

2. Compare all Machine Learning models.

3. Observe the selected best model.

4. Open **Diabetes Prediction** page.

5. Enter patient clinical information.

6. Click **Predict Diabetes**.

7. View prediction and probability.

""")

st.divider()

# -------------------------------------------------
# SIDEBAR GUIDE
# -------------------------------------------------

st.sidebar.success("Navigation")

st.sidebar.info("""
🏠 Home

🤖 Model Comparison

🩺 Diabetes Prediction
""")

# -------------------------------------------------
# FUTURE WORK
# -------------------------------------------------

st.header("🚀 Upcoming Features")

col1, col2 = st.columns(2)

with col1:

    st.info("SHAP Explainability")

    st.info("LIME Explainability")

    st.info("Feature Importance")

with col2:

    st.info("Model Performance")

    st.info("Research Insights")

    st.info("PDF Report")

st.divider()

# -------------------------------------------------
# DISCLAIMER
# -------------------------------------------------

st.warning("""
**Disclaimer**

This application is intended for educational, research, and
demonstration purposes only.

It is **not** a substitute for professional medical advice,
diagnosis, or treatment.
""")

# -------------------------------------------------
# FOOTER
# -------------------------------------------------

st.markdown(
"""
<div class='footer'>

Developed using ❤️ with Streamlit, Scikit-learn, Plotly, and Python.

</div>
""",
unsafe_allow_html=True
)