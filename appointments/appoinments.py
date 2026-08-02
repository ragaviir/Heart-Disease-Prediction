import streamlit as st
import sqlite3
from datetime import date

from appointments.hospital_data import hospital_data

DATABASE = "database/users.db"


def appointment_page(user):

    st.title("🩺 Doctor Appointment")

    patient = st.text_input("Patient Name")

    # -----------------------------
    # Select Area
    # -----------------------------
    area = st.selectbox(
        "📍 Select Area",
        list(hospital_data.keys())
    )

    # -----------------------------
    # Select Hospital
    # -----------------------------
    hospital = st.selectbox(
        "🏥 Select Hospital",
        list(hospital_data[area].keys())
    )

    # -----------------------------
    # Select Doctor
    # -----------------------------
    doctors = hospital_data[area][hospital]

    doctor_names = [d["name"] for d in doctors]

    doctor = st.selectbox(
        "👨‍⚕️ Select Doctor",
        doctor_names
    )

    selected_doctor = next(
        d for d in doctors
        if d["name"] == doctor
    )

    st.info(f"**Specialization:** {selected_doctor['specialization']}")
    st.info(f"**Hospital Contact:** {selected_doctor['phone']}")

    # -----------------------------
    # Appointment Date & Time
    # -----------------------------
    appointment_date = st.date_input(
        "📅 Appointment Date",
        min_value=date.today()
    )

    appointment_time = st.selectbox(
        "⏰ Appointment Time",
        [
            "09:00 AM",
            "10:00 AM",
            "11:00 AM",
            "12:00 PM",
            "02:00 PM",
            "03:00 PM",
            "04:00 PM",
            "05:00 PM"
        ]
    )

    # -----------------------------
    # Book Appointment
    # -----------------------------
    if st.button("✅ Book Appointment"):

        if patient.strip() == "":
            st.warning("Please enter patient name.")
            return

        conn = sqlite3.connect(DATABASE)
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO appointments
            (
                user_id,
                patient_name,
                area,
                hospital,
                doctor,
                specialization,
                appointment_date,
                appointment_time,
                status,
                created_at
            )
            VALUES (?,?,?,?,?,?,?,?,?,datetime('now'))
        """,
        (
            user["id"],
            patient,
            area,
            hospital,
            doctor,
            selected_doctor["specialization"],
            str(appointment_date),
            appointment_time,
            "Booked"
        ))

        conn.commit()
        conn.close()

        st.success("✅ Appointment Booked Successfully!")

    # -----------------------------
    # Appointment History
    # -----------------------------
    st.divider()

    st.subheader("📅 Upcoming Appointments")

    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()

    cur.execute("""
        SELECT
            patient_name,
            area,
            hospital,
            doctor,
            specialization,
            appointment_date,
            appointment_time,
            status
        FROM appointments
        WHERE user_id=?
        ORDER BY appointment_date
    """, (user["id"],))

    rows = cur.fetchall()

    conn.close()

    if rows:

        for row in rows:

            st.info(f"""
👤 **Patient:** {row[0]}

📍 **Area:** {row[1]}

🏥 **Hospital:** {row[2]}

👨‍⚕️ **Doctor:** {row[3]}

❤️ **Specialization:** {row[4]}

📅 **Date:** {row[5]}

⏰ **Time:** {row[6]}

📌 **Status:** {row[7]}
""")

    else:

        st.warning("No appointments booked.")