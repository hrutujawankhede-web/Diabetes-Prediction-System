import streamlit as st
import pandas as pd
import numpy as np
import pickle
import sqlite3
from datetime import datetime

# ----------------------------
# PAGE CONFIG
# ----------------------------

st.set_page_config(
    page_title="Diabetes Prediction System",
    page_icon="🩺",
    layout="wide"
)

# ----------------------------
# LOAD MODEL
# ----------------------------

model = pickle.load(open("models/diabetes_model.pkl", "rb"))
scaler = pickle.load(open("models/scaler.pkl", "rb"))

# ----------------------------
# DATABASE
# ----------------------------

conn = sqlite3.connect("diabetes.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    prediction TEXT,
    risk_score REAL,
    risk_level TEXT
)
""")

conn.commit()

# ----------------------------
# SIDEBAR
# ----------------------------

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🔍 Predict Diabetes",
        "📊 Analytics Dashboard",
        "📜 Prediction History"
    ]
)

# =====================================================
# HOME PAGE
# =====================================================

if menu == "🏠 Home":

    st.title("🩺 Diabetes Prediction System")

    st.markdown("""
    ### AI & Machine Learning Based Health Risk Assessment

    Features:

    ✅ Diabetes Prediction

    ✅ Risk Score Analysis

    ✅ Diet Recommendation

    ✅ Exercise Recommendation

    ✅ Prediction History

    ✅ Analytics Dashboard

    ✅ SQLite Database Storage
    """)

# =====================================================
# PREDICTION PAGE
# =====================================================

elif menu == "🔍 Predict Diabetes":

    st.title("🔍 Diabetes Prediction")

    col1, col2 = st.columns(2)

    with col1:

        pregnancies = st.number_input(
            "Pregnancies",
            min_value=0,
            value=0
        )

        glucose = st.number_input(
            "Glucose",
            min_value=0,
            value=120
        )

        bloodpressure = st.number_input(
            "Blood Pressure",
            min_value=0,
            value=70
        )

        skinthickness = st.number_input(
            "Skin Thickness",
            min_value=0,
            value=20
        )

    with col2:

        insulin = st.number_input(
            "Insulin",
            min_value=0,
            value=80
        )

        bmi = st.number_input(
            "BMI",
            min_value=0.0,
            value=25.0
        )

        dpf = st.number_input(
            "Diabetes Pedigree Function",
            min_value=0.0,
            value=0.5
        )

        age = st.number_input(
            "Age",
            min_value=1,
            value=25
        )

    if st.button("Predict Diabetes"):

        data = np.array([
            [
                pregnancies,
                glucose,
                bloodpressure,
                skinthickness,
                insulin,
                bmi,
                dpf,
                age
            ]
        ])

        scaled_data = scaler.transform(data)

        prediction = model.predict(scaled_data)

        probability = model.predict_proba(scaled_data)

        risk_score = probability[0][1] * 100

        if prediction[0] == 1:
            result = "Diabetic"
        else:
            result = "Non-Diabetic"

        if risk_score < 25:
            level = "Low Risk"
        elif risk_score < 50:
            level = "Moderate Risk"
        elif risk_score < 75:
            level = "High Risk"
        else:
            level = "Very High Risk"

        st.success(f"Prediction : {result}")

        st.info(f"Risk Score : {risk_score:.2f}%")

        st.warning(f"Risk Level : {level}")

        # ----------------------------
        # DIET PLAN
        # ----------------------------

        if risk_score >= 75:

            diet = [
                "Oats",
                "Green Vegetables",
                "Brown Rice",
                "Low GI Fruits",
                "Drink More Water"
            ]

            exercise = [
                "30 Minute Walk",
                "Cycling",
                "Light Cardio",
                "Stretching"
            ]

        elif risk_score >= 50:

            diet = [
                "Whole Grains",
                "Salads",
                "Vegetables",
                "Fresh Fruits"
            ]

            exercise = [
                "20 Minute Walk",
                "Yoga",
                "Basic Exercises"
            ]

        else:

            diet = [
                "Balanced Diet",
                "Fruits",
                "Vegetables"
            ]

            exercise = [
                "Daily Walking",
                "Regular Physical Activity"
            ]

        st.subheader("🍎 Recommended Diet")

        for item in diet:
            st.write("•", item)

        st.subheader("🏃 Exercise Plan")

        for item in exercise:
            st.write("•", item)

        # ----------------------------
        # SAVE TO DATABASE
        # ----------------------------

        cursor.execute(
            """
            INSERT INTO predictions
            (date,prediction,risk_score,risk_level)
            VALUES(?,?,?,?)
            """,
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                result,
                float(risk_score),
                level
            )
        )

        conn.commit()

# =====================================================
# ANALYTICS PAGE
# =====================================================

elif menu == "📊 Analytics Dashboard":

    st.title("📊 Analytics Dashboard")

    try:

        df = pd.read_csv("data/cleaned_diabetes.csv")

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        st.subheader("Dataset Statistics")
        st.dataframe(df.describe())

        st.subheader("Correlation Matrix")
        st.dataframe(df.corr())

    except:
        st.error("Dataset not found.")

# =====================================================
# HISTORY PAGE
# =====================================================

elif menu == "📜 Prediction History":

    st.title("📜 Prediction History")

    history = pd.read_sql_query(
        "SELECT * FROM predictions",
        conn
    )

    st.dataframe(history)

    if len(history) > 0:

        st.subheader("Risk Trend")

        chart_df = history[["risk_score"]]

        st.line_chart(chart_df)
