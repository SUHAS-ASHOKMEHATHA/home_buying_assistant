# services/prediction_service.py

import joblib
import pandas as pd
import numpy as np
import os
from xgboost import XGBClassifier

# ==============================
# 📦 LOAD MODEL + SCALER + COLUMNS
# ==============================
BASE_DIR = os.path.dirname(__file__)

MODEL_PATH = os.path.join(BASE_DIR, "../models/loan_model.json")
SCALER_PATH = os.path.join(BASE_DIR, "../models/scaler.pkl")
COLUMNS_PATH = os.path.join(BASE_DIR, "../models/feature_columns.pkl")

# Load XGBoost model (JSON)
model = XGBClassifier()
model.load_model(MODEL_PATH)

# Load scaler + columns
scaler = joblib.load(SCALER_PATH)
FEATURE_COLUMNS = joblib.load(COLUMNS_PATH)


# ==============================
# 🤖 PREDICTION FUNCTION
# ==============================
def predict_loan(features):

    try:
        # ==============================
        # ✅ VALIDATION
        # ==============================
        if not isinstance(features, list):
            raise ValueError("Features must be a list")

        if len(features) != 11:
            raise ValueError("Expected 11 input features")

        # ==============================
        # 🔹 EXTRACT INPUTS
        # ==============================
        (
            gender,
            married,
            dependents,
            education,
            self_emp,
            income,
            co_income,
            loan,
            term,
            credit,
            area
        ) = features

        # ==============================
        # 🔥 FEATURE ENGINEERING (SAFE)
        # ==============================
        total_income = income + co_income
        income_loan_ratio = total_income / (loan + 1)
        emi = loan / (term + 1)

        # ==============================
        # 🔥 LOG TRANSFORM
        # ==============================
        income = np.log1p(income)
        co_income = np.log1p(co_income)
        loan = np.log1p(loan)
        total_income = np.log1p(total_income)

        # ==============================
        # 🔄 BUILD FEATURE DICT
        # ==============================
        data = {
            "ApplicantIncome": income,
            "CoapplicantIncome": co_income,
            "LoanAmount": loan,
            "Loan_Amount_Term": term,
            "Credit_History": credit,
            "TotalIncome": total_income,
            "Income_Loan_Ratio": income_loan_ratio,
            "EMI": emi,

            "Gender_Male": gender,
            "Married_Yes": married,

            "Dependents_1": 1 if dependents == 1 else 0,
            "Dependents_2": 1 if dependents == 2 else 0,
            "Dependents_3+": 1 if dependents == 3 else 0,

            "Education_Not Graduate": education,
            "Self_Employed_Yes": self_emp,

            "Property_Area_Semiurban": 1 if area == 1 else 0,
            "Property_Area_Urban": 1 if area == 2 else 0
        }

        # ==============================
        # 📊 CONVERT TO DATAFRAME
        # ==============================
        df = pd.DataFrame([data])

        # Add missing columns (important for safety)
        for col in FEATURE_COLUMNS:
            if col not in df.columns:
                df[col] = 0

        # Ensure correct order
        df = df[FEATURE_COLUMNS]

        # ==============================
        # 🔢 APPLY SCALING
        # ==============================
        df_scaled = scaler.transform(df)

        # ==============================
        # 🤖 PREDICT
        # ==============================
        prediction = model.predict(df_scaled)[0]

        result = "Approved" if prediction == 1 else "Rejected"

        return {
            "prediction": result,
            "code": int(prediction)
        }

    except Exception as e:
        print("❌ PREDICTION ERROR:", str(e))

        return {
            "prediction": "Error",
            "code": -1,
            "message": str(e)
        }