import streamlit as st
import sqlite3
import pandas as pd

DATABASE = "database/users.db"


def home_page(user):

    st.markdown(
        f"""
# ❤️ Welcome, {user['fullname']}

### Smart Heart Disease Prediction & Healthcare System
"""
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:

        st.info("""
❤️

Heart Disease

Prediction
""")

    with c2:

        st.success("""
📄

Medical

Reports
""")

    with c3:

        st.warning("""
📅

Appointments
""")

    st.divider()

    conn = sqlite3.connect(DATABASE)

    df = pd.read_sql_query(

        "SELECT * FROM predictions WHERE user_id=?",

        conn,

        params=(user["id"],)

    )

    conn.close()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Predictions", len(df))

    if len(df):

        col2.metric(
            "Average Score",
            round(df["heart_score"].mean(), 1)
        )

        col3.metric(
            "High Risk",
            len(df[df["prediction"] == "High Risk"])
        )

        col4.metric(
            "Low Risk",
            len(df[df["prediction"] == "Low Risk"])
        )

    else:

        col2.metric("Average Score", 0)

        col3.metric("High Risk", 0)

        col4.metric("Low Risk", 0)

    st.divider()

    st.subheader("💡 Daily Heart Health Tip")

    tips = [

        "🚶 Walk at least 30 minutes every day.",

        "🥗 Eat more fruits and vegetables.",

        "💧 Drink 2–3 litres of water.",

        "😴 Sleep for 7–8 hours.",

        "🚭 Avoid smoking.",

        "🧘 Reduce stress."

    ]

    import random

    st.success(random.choice(tips))