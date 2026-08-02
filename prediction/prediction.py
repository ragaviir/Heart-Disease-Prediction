import email

import streamlit as st
import pandas as pd
import joblib
from recommendation.recommendations import get_recommendation
from database.database import save_prediction
from reports.pdf_report import generate_pdf
from email_service.email_sender import send_report
from explainability.explain import explain_prediction
# ==========================================
# Load Trained Model
# ==========================================

model = joblib.load("models/heart_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# ==========================================
# Input Mappings
# ==========================================

gender_map = {
    "Male": 1,
    "Female": 0
}

cp_map = {
    "Typical Angina": 0,
    "Atypical Angina": 1,
    "Non-anginal Pain": 2,
    "Asymptomatic": 3
}

yes_no = {
    "No": 0,
    "Yes": 1
}

# ==========================================
# Prediction Page
# ==========================================

def prediction_page(user_id):

    st.title("❤️ Heart Disease Prediction")

    st.markdown(
        "Fill in the patient's details below to predict the risk of heart disease."
    )

    st.divider()

    # -----------------------------
    # Patient Information
    # -----------------------------

    patient = st.text_input(
        "👤 Patient Name",
        placeholder="Enter patient name"
    )

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=35
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        cp = st.selectbox(
            "Chest Pain Type",
            [
                "Typical Angina",
                "Atypical Angina",
                "Non-anginal Pain",
                "Asymptomatic"
            ]
        )

        bp = st.number_input(
            "Resting Blood Pressure (mmHg)",
            min_value=80,
            max_value=220,
            value=120
        )

    with col2:

        chol = st.number_input(
            "Cholesterol (mg/dL)",
            min_value=100,
            max_value=600,
            value=220
        )

        sugar = st.selectbox(
            "High Blood Sugar",
            ["No", "Yes"]
        )

        hr = st.number_input(
            "Maximum Heart Rate",
            min_value=60,
            max_value=220,
            value=150
        )

        exercise = st.selectbox(
            "Chest Pain During Exercise",
            ["No", "Yes"]
        )

    st.divider()

    # -----------------------------
    # Validate Input
    # -----------------------------

    if st.button("🔍 Predict Heart Disease", use_container_width=True):

        if patient.strip() == "":

            st.warning("⚠ Please enter the patient name.")

            return

        # -----------------------------
        # Prepare Data
        # -----------------------------

        input_data = pd.DataFrame(

            [[

                age,

                gender_map[gender],

                cp_map[cp],

                bp,

                chol,

                yes_no[sugar],

                hr,

                yes_no[exercise]

            ]],

            columns=[

                "age",

                "sex",

                "cp",

                "trestbps",

                "chol",

                "fbs",

                "thalch",

                "exang"

            ]

        )

        input_scaled = scaler.transform(input_data)
                # ==========================================
        # Prediction
        # ==========================================

        prediction = model.predict(input_scaled)[0]

        probability = model.predict_proba(input_scaled)[0]

        if prediction == 0:

            risk = "Low Risk"

            confidence = probability[0]

            heart_score = int(confidence * 100)

            risk_color = "green"

        else:

            risk = "High Risk"

            confidence = probability[1]

            heart_score = int(confidence * 100)

            risk_color = "red"

        st.divider()

        st.subheader("Prediction Result")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "❤️ Heart Health Score",
                f"{heart_score}/100"
            )

            st.progress(heart_score)

        with col2:

            st.metric(
                "Prediction Confidence",
                f"{confidence*100:.2f}%"
            )

            if risk == "Low Risk":

                st.success("🟢 LOW RISK")

            else:

                st.error("🔴 HIGH RISK")

        st.divider()

        
        # ==========================================
        # Personalized Recommendations
        # ==========================================

        st.subheader("🥗 Personalized Recommendations")

        recommendations = get_recommendation(
            age,
            bp,
            chol,
            sugar,
            risk
        )

        for item in recommendations:

            st.write(f"✅ {item}")


        recommendation = "\n".join(recommendations)

        st.divider()
        # ==========================================
        # AI Explainability
# ==========================================

        explain_prediction(input_data)

        st.divider()
                # ==========================================
        # Save Prediction to Database
        # ==========================================

        try:

            save_prediction(

                user_id=user_id,

                patient_name=patient,

                age=age,

                gender=gender,

                chest_pain=cp,

                bp=bp,

                chol=chol,

                sugar=sugar,

                heart_rate=hr,

                exercise=exercise,

                prediction=risk,

                probability=round(confidence, 2),

                score=heart_score,

                recommendation=recommendation

            )

            st.success("✅ Prediction saved successfully!")

        except Exception as e:

            st.error(f"Database Error: {e}")

        # ==========================================
        # Generate PDF Report
        # ==========================================

        pdf_file = None
        try:

            pdf_file = generate_pdf(

                patient=patient,

                age=age,

                gender=gender,

                prediction=risk,

                score=heart_score,

                probability=round(confidence, 2),

                bp=bp,

                chol=chol,

                sugar=sugar,

                hr=hr,

                exercise=exercise,

                recommendation=recommendation

            )

            with open(pdf_file, "rb") as pdf:

                st.download_button(

                    label="📄 Download Medical Report",

                    data=pdf,

                    file_name=f"{patient}_HeartCare_Report.pdf",

                    mime="application/pdf",

                    use_container_width=True

                )

        except Exception as e:

            st.error(f"PDF Error: {e}")

        st.divider()

        if pdf_file:
            email = st.text_input(
                "📧 Enter Patient Email"
            )

            if st.button("Send Report by Email"):

                if email.strip() == "":

                    st.warning("Enter email.")

                else:

                    try:
                        send_report(

                            email,

                            patient,

                            pdf_file

                        )
                        st.success("📧 Report Sent Successfully!")
                    except Exception as e:
                        st.error(f"Email Error: {e}")

        # ==========================================
        # Additional Information
        # ==========================================

        with st.expander("📖 About This Prediction"):

            st.write(
                """
This prediction is generated using a Machine Learning model trained on historical heart disease data.

⚠ **Disclaimer**

This application is designed for educational and research purposes only.

It should **not** replace professional medical diagnosis or advice.

Please consult a qualified healthcare professional for medical decisions.
                """
            )
