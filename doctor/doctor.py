import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

DATABASE = "database/users.db"

def doctor_page():

    st.title("👨‍⚕️ Doctor Consultation")

    conn = sqlite3.connect(DATABASE)

    predictions = pd.read_sql_query(
        "SELECT id, patient_name, prediction FROM predictions ORDER BY id DESC",
        conn
    )

    if predictions.empty:
        st.info("No patients available.")
        conn.close()
        return

    patient = st.selectbox(
        "Select Patient",
        predictions["patient_name"]
    )

    prediction_id = predictions.loc[
        predictions["patient_name"] == patient,
        "id"
    ].values[0]

    doctor = st.text_input(
        "Doctor Name"
    )

    diagnosis = st.text_area(
        "Diagnosis"
    )

    prescription = st.text_area(
        "Prescription"
    )

    notes = st.text_area(
        "Additional Notes"
    )

    if st.button("Save Consultation"):

        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO doctor_notes(
            prediction_id,
            doctor_name,
            diagnosis,
            prescription,
            notes,
            created_at
        )
        VALUES(?,?,?,?,?,?)
        """,(
            prediction_id,
            doctor,
            diagnosis,
            prescription,
            notes,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        st.success("Consultation saved successfully.")

    conn.close()