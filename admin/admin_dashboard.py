import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

DATABASE = "database/users.db"


def admin_dashboard(user):

    # Allow only Admin
    if user.get("role") != "Admin":

        st.error("🚫 Access Denied! Only Admin can access this page.")

        return

    st.title("🛠 HeartCare AI Admin Dashboard")

    conn = sqlite3.connect(DATABASE)

    users = pd.read_sql_query(
        "SELECT * FROM users",
        conn
    )

    predictions = pd.read_sql_query(
        "SELECT * FROM predictions",
        conn
    )

    appointments = pd.read_sql_query(
        "SELECT * FROM appointments",
        conn
    )

    conn.close()

    total_users = len(users)
    total_predictions = len(predictions)
    total_appointments = len(appointments)

    high = len(
        predictions[
            predictions["prediction"] == "High Risk"
        ]
    )

    low = len(
        predictions[
            predictions["prediction"] == "Low Risk"
        ]
    )

    avg_score = 0

    if total_predictions > 0:
        avg_score = round(
            predictions["heart_score"].mean(),
            1
        )

    # ===============================
    # Dashboard Cards
    # ===============================

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "👥 Users",
        total_users
    )

    c2.metric(
        "❤️ Predictions",
        total_predictions
    )

    c3.metric(
        "📅 Appointments",
        total_appointments
    )

    c4, c5, c6 = st.columns(3)

    c4.metric(
        "🟢 Low Risk",
        low
    )

    c5.metric(
        "🔴 High Risk",
        high
    )

    c6.metric(
        "❤️ Avg Score",
        avg_score
    )

    st.divider()

    # ===============================
    # Charts
    # ===============================

    if total_predictions > 0:

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Risk Distribution")

            fig = px.pie(

                predictions,

                names="prediction",

                hole=.5

            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            st.subheader("Gender Distribution")

            fig = px.bar(

                predictions.groupby("gender")
                .size()
                .reset_index(name="Count"),

                x="gender",

                y="Count",

                text="Count"

            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.divider()

    # ===============================
    # Users
    # ===============================

    st.subheader("👥 Registered Users")

    st.dataframe(

        users,

        hide_index=True,

        use_container_width=True

    )

    st.divider()

    # ===============================
    # Prediction History
    # ===============================

    st.subheader("❤️ Prediction Records")

    st.dataframe(

        predictions,

        hide_index=True,

        use_container_width=True

    )

    st.divider()

    # ===============================
    # Appointments
    # ===============================

    st.subheader("📅 Appointments")

    st.dataframe(

        appointments,

        hide_index=True,

        use_container_width=True

    )

    st.divider()

    # ===============================
    # Download CSV
    # ===============================

    st.subheader("⬇ Export Data")

    csv = predictions.to_csv(index=False)

    st.download_button(

        "📄 Download Predictions CSV",

        csv,

        "predictions.csv",

        "text/csv"

    )