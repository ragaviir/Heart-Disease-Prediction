import streamlit as st
import sqlite3
import pandas as pd

DATABASE = "database/users.db"


def profile_page(user):

    st.title("👤 My Profile")

    conn = sqlite3.connect(DATABASE)

    # ------------------------
    # User Details
    # ------------------------

    query = """
    SELECT fullname,email,phone,created_at
    FROM users
    WHERE id=?
    """

    details = pd.read_sql_query(
        query,
        conn,
        params=(user["id"],)
    )

    st.subheader("Personal Information")

    st.text_input(
        "Full Name",
        value=details.iloc[0]["fullname"],
        disabled=True
    )

    st.text_input(
        "Email",
        value=details.iloc[0]["email"],
        disabled=True
    )

    st.text_input(
        "Phone Number",
        value=details.iloc[0]["phone"],
        disabled=True
    )

    st.text_input(
        "Member Since",
        value=details.iloc[0]["created_at"],
        disabled=True
    )

    st.divider()

    # ------------------------
    # Statistics
    # ------------------------

    predictions = pd.read_sql_query(
        "SELECT * FROM predictions WHERE user_id=?",
        conn,
        params=(user["id"],)
    )

    conn.close()

    total = len(predictions)

    high = len(predictions[predictions["prediction"] == "High Risk"])

    low = len(predictions[predictions["prediction"] == "Low Risk"])

    avg = 0

    if total > 0:
        avg = round(predictions["heart_score"].mean(), 1)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Predictions", total)

    c2.metric("Low Risk", low)

    c3.metric("High Risk", high)

    c4.metric("Average Score", avg)

    st.divider()

    st.subheader("Recent Predictions")

    if total == 0:

        st.info("No prediction history available.")

    else:

        st.dataframe(

            predictions[[
                "patient_name",
                "prediction",
                "heart_score",
                "created_at"
            ]].tail(5),

            hide_index=True,

            use_container_width=True

        )