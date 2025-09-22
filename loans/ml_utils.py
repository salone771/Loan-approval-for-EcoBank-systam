# loans/ml_utils.py

import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
import numpy as np

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")

# Ensure folders exist
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

# File paths
DATA_PATH = os.path.join(DATA_DIR, "loan_dataset.csv")
MODEL_PATH = os.path.join(MODEL_DIR, "loan_model.joblib")


# -----------------------------
# Train model function
# -----------------------------
def train_model(data_path=DATA_PATH):
    """
    Train a Random Forest classifier and save the model.
    """
    # Load dataset
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Dataset not found at {data_path}")

    df = pd.read_csv(data_path)

    # Features and target
    X = df[['marital_status', 'education', 'employment_status', 'loan_amount', 'income']]
    y = df['approved']

    # One-hot encode categorical features
    X_cat = X[['marital_status', 'education', 'employment_status']]
    X_num = X[['loan_amount', 'income']]

    encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
    X_encoded = encoder.fit_transform(X_cat)

    # Combine numerical and encoded categorical
    X_final = np.hstack([X_num.values, X_encoded])

    # Split data (70% train, 30% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X_final, y, test_size=0.3, random_state=42
    )

    # Train Random Forest
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)

    # Save model and encoder together
    joblib.dump({'model': clf, 'encoder': encoder}, MODEL_PATH)
    print(f"✅ Model trained and saved at {MODEL_PATH}")


# -----------------------------
# Predict loan function
# -----------------------------
def predict_loan(marital_status, education, employment_status, loan_amount, income):
    """
    Predict loan approval using saved model.
    Returns "Approved" or "Rejected".
    """
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Model not found! Train the model first using train_model()")

    # Load model and encoder
    saved = joblib.load(MODEL_PATH)
    clf = saved['model']
    encoder = saved['encoder']

    # Prepare input
    input_cat = pd.DataFrame([{
        'marital_status': marital_status,
        'education': education,
        'employment_status': employment_status
    }])
    input_num = np.array([[loan_amount, income]])

    input_encoded = encoder.transform(input_cat)
    input_final = np.hstack([input_num, input_encoded])

    # Predict
    pred = clf.predict(input_final)[0]
    return "Approved" if pred == 1 else "Rejected"


# -----------------------------
# Optional: auto-train if model not exists
# -----------------------------
if not os.path.exists(MODEL_PATH):
    if os.path.exists(DATA_PATH):
        train_model()
    else:
        print(f"⚠️ No dataset found at {DATA_PATH}. Please create loan_dataset.csv first.")
