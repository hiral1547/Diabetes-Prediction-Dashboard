import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

# -----------------------------------
# Create folders
# -----------------------------------

os.makedirs("models", exist_ok=True)
os.makedirs("results", exist_ok=True)

# -----------------------------------
# Load Dataset
# -----------------------------------

df = pd.read_csv("dataset/diabetes.csv")

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# -----------------------------------
# Feature Scaling
# -----------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# -----------------------------------
# Train Test Split
# -----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# -----------------------------------
# Models
# -----------------------------------

models = {

    "Logistic Regression":
        LogisticRegression(max_iter=1000),

    "Decision Tree":
        DecisionTreeClassifier(random_state=42),

    "Random Forest":
        RandomForestClassifier(
            n_estimators=200,
            random_state=42
        ),

    "KNN":
        KNeighborsClassifier(),

    "SVM":
        SVC(probability=True),

    "XGBoost":
        XGBClassifier(
            eval_metric="logloss",
            random_state=42
        )

}

results = []

best_accuracy = 0
best_model = None
best_model_name = ""

# -----------------------------------
# Train Models
# -----------------------------------

for name, model in models.items():

    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    prob = model.predict_proba(X_test)[:,1]

    accuracy = accuracy_score(y_test, pred)

    precision = precision_score(y_test, pred)

    recall = recall_score(y_test, pred)

    f1 = f1_score(y_test, pred)

    roc = roc_auc_score(y_test, prob)

    results.append({

        "Model":name,

        "Accuracy":round(accuracy,4),

        "Precision":round(precision,4),

        "Recall":round(recall,4),

        "F1 Score":round(f1,4),

        "ROC AUC":round(roc,4)

    })

    if accuracy > best_accuracy:

        best_accuracy = accuracy

        best_model = model

        best_model_name = name

# -----------------------------------
# Save Results
# -----------------------------------

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Accuracy",
    ascending=False
)

results_df.to_csv(
    "results/model_comparison.csv",
    index=False
)

joblib.dump(
    best_model,
    "models/best_model.pkl"
)

joblib.dump(
    scaler,
    "models/scaler.pkl"
)

print("="*60)
print("MODEL COMPARISON")
print("="*60)

print(results_df)

print("\nBest Model :", best_model_name)
print("Accuracy :", round(best_accuracy*100,2),"%")

print("\nSaved Successfully!")