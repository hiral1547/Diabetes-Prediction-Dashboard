import streamlit as st
import pandas as pd
import plotly.express as px
import os

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Model Comparison",
    page_icon="🤖",
    layout="wide"
)

# =====================================================
# TITLE
# =====================================================

st.title("🤖 Machine Learning Model Comparison")

st.write("""
This page compares the performance of different Machine Learning
algorithms used for diabetes prediction.

The best-performing model is automatically selected and saved
for use in the Diabetes Prediction page.
""")

st.divider()

# =====================================================
# CHECK FILE
# =====================================================

CSV_PATH = "results/model_comparison.csv"

if not os.path.exists(CSV_PATH):
    st.error(
        "Model comparison file not found.\n\n"
        "Please run train_models.py first."
    )
    st.stop()

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(CSV_PATH)

# =====================================================
# PERFORMANCE TABLE
# =====================================================

st.header("📊 Model Performance Comparison")

st.dataframe(
    df,
    use_container_width=True
)

st.divider()

# =====================================================
# BEST MODEL
# =====================================================

best_model = df.iloc[0]

st.success(f"""
🏆 **Best Model Selected**

**Model :** {best_model['Model']}

**Accuracy :** {best_model['Accuracy']*100:.2f}%

This model achieved the highest prediction accuracy
among all evaluated machine learning algorithms.
""")

st.divider()

# =====================================================
# BAR CHART
# =====================================================

st.header("📈 Accuracy Comparison")

fig = px.bar(
    df,
    x="Model",
    y="Accuracy",
    color="Accuracy",
    text=df["Accuracy"].apply(lambda x: f"{x*100:.1f}%"),
    color_continuous_scale="Blues"
)

fig.update_traces(
    textposition="outside"
)

fig.update_layout(
    xaxis_title="Machine Learning Models",
    yaxis_title="Accuracy",
    yaxis=dict(range=[0,1]),
    height=500
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# =====================================================
# METRIC CARDS
# =====================================================

st.header("📌 Performance Metrics")

selected_model = st.selectbox(
    "Select Model",
    df["Model"]
)

row = df[df["Model"] == selected_model].iloc[0]

c1, c2, c3 = st.columns(3)

c4, c5 = st.columns(2)

c1.metric(
    "Accuracy",
    f"{row['Accuracy']*100:.2f}%"
)

c2.metric(
    "Precision",
    f"{row['Precision']*100:.2f}%"
)

c3.metric(
    "Recall",
    f"{row['Recall']*100:.2f}%"
)

c4.metric(
    "F1 Score",
    f"{row['F1 Score']*100:.2f}%"
)

c5.metric(
    "ROC-AUC",
    f"{row['ROC AUC']*100:.2f}%"
)

st.divider()

# =====================================================
# RADAR CHART
# =====================================================

st.header("📊 Model Performance Profile")

radar_df = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "ROC AUC"
    ],
    "Value": [
        row["Accuracy"],
        row["Precision"],
        row["Recall"],
        row["F1 Score"],
        row["ROC AUC"]
    ]
})

fig2 = px.line_polar(
    radar_df,
    r="Value",
    theta="Metric",
    line_close=True
)

fig2.update_traces(fill='toself')

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.divider()

# =====================================================
# MODEL RANKING
# =====================================================

st.header("🥇 Model Ranking")

ranking = df.sort_values(
    by="Accuracy",
    ascending=False
).reset_index(drop=True)

ranking.index = ranking.index + 1

st.table(
    ranking[["Model", "Accuracy"]]
)

st.divider()

# =====================================================
# MODEL SELECTION JUSTIFICATION
# =====================================================

st.header("🎯 Model Selection Justification")

st.info(f"""
Six supervised Machine Learning algorithms were evaluated using
the same training and testing dataset.

The evaluation considered the following metrics:

• Accuracy

• Precision

• Recall

• F1 Score

• ROC-AUC

Among all evaluated models, **{best_model['Model']}**
achieved the highest overall performance and was therefore
selected as the final prediction model.

The trained model has been saved as:

models/best_model.pkl

and is automatically loaded by the Diabetes Prediction page.
""")

st.divider()

# =====================================================
# CONCLUSION
# =====================================================

st.header("📑 Conclusion")

st.success(f"""
After comparing six Machine Learning algorithms,
**{best_model['Model']}** demonstrated the best predictive
performance for diabetes prediction.

Therefore, it has been selected as the production model
used in this dashboard.
""")