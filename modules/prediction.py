import streamlit as st
import sqlite3
import numpy as np

from reports.pdf_report import create_report


def show_prediction(model, scaler):

    st.title("🩺 Heart Disease Prediction")

    st.write(
        "Enter patient details below to predict heart disease risk."
    )

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=45
        )

        sex = st.selectbox(
            "Sex",
            [
                "Female",
                "Male"
            ]
        )

        cp = st.selectbox(
            "Chest Pain Type",
            [
                "Typical Angina",
                "Atypical Angina",
                "Non-Anginal",
                "Asymptomatic"
            ]
        )

        trestbps = st.number_input(
            "Resting Blood Pressure",
            min_value=80,
            max_value=250,
            value=120
        )

        chol = st.number_input(
            "Cholesterol",
            min_value=100,
            max_value=600,
            value=200
        )

        fbs = st.selectbox(
            "Fasting Blood Sugar > 120 mg/dL",
            [
                "No",
                "Yes"
            ]
        )

        restecg = st.selectbox(
            "Resting ECG",
            [
                "Normal",
                "ST-T Abnormality",
                "LV Hypertrophy"
            ]
        )

    with col2:

        thalch = st.number_input(
            "Maximum Heart Rate",
            min_value=60,
            max_value=220,
            value=150
        )

        exang = st.selectbox(
            "Exercise Induced Angina",
            [
                "No",
                "Yes"
            ]
        )

        oldpeak = st.number_input(
            "Old Peak",
            min_value=0.0,
            max_value=10.0,
            value=1.0
        )

        slope = st.selectbox(
            "Slope",
            [
                "Upsloping",
                "Flat",
                "Downsloping"
            ]
        )

        ca = st.selectbox(
            "Major Vessels",
            [
                0,
                1,
                2,
                3
            ]
        )

        thal = st.selectbox(
            "Thal",
            [
                "Normal",
                "Fixed Defect",
                "Reversible Defect"
            ]
        )

    st.divider()

    if st.button(
        "🔍 Predict Risk",
        use_container_width=True
    ):

        if model is None or scaler is None:

            st.error(
                "Model not loaded. Please train the model first."
            )

            return

        sex = 1 if sex == "Male" else 0

        fbs = 1 if fbs == "Yes" else 0

        exang = 1 if exang == "Yes" else 0

        cp_map = {
            "Typical Angina": 0,
            "Atypical Angina": 1,
            "Non-Anginal": 2,
            "Asymptomatic": 3
        }

        restecg_map = {
            "Normal": 0,
            "ST-T Abnormality": 1,
            "LV Hypertrophy": 2
        }

        slope_map = {
            "Upsloping": 0,
            "Flat": 1,
            "Downsloping": 2
        }

        thal_map = {
            "Normal": 0,
            "Fixed Defect": 1,
            "Reversible Defect": 2
        }

        input_data = np.array([[
            age,
            sex,
            cp_map[cp],
            trestbps,
            chol,
            fbs,
            restecg_map[restecg],
            thalch,
            exang,
            oldpeak,
            slope_map[slope],
            ca,
            thal_map[thal]
        ]])

        try:

            scaled_data = scaler.transform(
                input_data
            )

            prediction = model.predict(
                scaled_data
            )[0]

            probability = round(
                model.predict_proba(
                    scaled_data
                )[0][1] * 100,
                2
            )

            if prediction == 1:

                result = "High Risk"

                st.error(
                    "🔴 High Risk Detected"
                )

            else:

                result = "Low Risk"

                st.success(
                    "🟢 Low Risk Detected"
                )

            st.metric(
                "Risk Probability",
                f"{probability}%"
            )

            conn = sqlite3.connect(
                "heartcare.db"
            )

            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO predictions
                (
                    user_id,
                    prediction,
                    probability
                )
                VALUES
                (
                    ?, ?, ?
                )
                """,
                (
                    st.session_state.user_id,
                    result,
                    probability
                )
            )

            conn.commit()
            conn.close()

            st.success(
                "Prediction saved successfully."
            )

            try:

                filename = (
                    f"report_{st.session_state.user_id}.pdf"
                )

                create_report(
                    filename,
                    st.session_state.username,
                    result,
                    probability
                )

                with open(
                    filename,
                    "rb"
                ) as pdf_file:

                    st.download_button(
                        "📄 Download PDF Report",
                        pdf_file,
                        file_name=filename,
                        mime="application/pdf"
                    )

            except Exception as pdf_error:

                st.warning(
                    f"PDF Error: {pdf_error}"
                )

        except Exception as e:

            st.error(
                f"Prediction Error: {e}"
            )