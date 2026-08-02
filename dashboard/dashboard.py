import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

DATABASE = "database/users.db"


def load_data():

    conn = sqlite3.connect(DATABASE)

    df = pd.read_sql_query(
        "SELECT * FROM predictions",
        conn
    )

    conn.close()

    return df


def dashboard_page(user_id):

    st.title("📊 HeartCare AI Dashboard")

    df = load_data()

    if df.empty:

        st.warning("No prediction history available.")

        return

    # -----------------------------
    # Filter Logged-in User
    # -----------------------------

    df = df[df["user_id"] == user_id]

    if df.empty:

        st.info("No patient history found.")

        return

    # =============================
    # KPI Cards
    # =============================

    total = len(df)

    high = len(df[df["prediction"] == "High Risk"])

    low = len(df[df["prediction"] == "Low Risk"])

    avg_score = round(df["heart_score"].mean(), 1)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("👥 Total Predictions", total)

    c2.metric("🟢 Low Risk", low)

    c3.metric("🔴 High Risk", high)

    c4.metric("❤️ Avg Heart Score", avg_score)

    st.divider()

    # =============================
    # Risk Distribution Pie Chart
    # =============================

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Risk Distribution")

        fig = px.pie(

            df,

            names="prediction",

            hole=.5,

            color="prediction",

            color_discrete_map={

                "Low Risk": "green",

                "High Risk": "red"

            }

        )

        st.plotly_chart(fig, use_container_width=True)

    # =============================
    # Gender Distribution
    # =============================

    with col2:

        st.subheader("Gender Distribution")

        fig = px.bar(

            df.groupby("gender").size().reset_index(name="Count"),

            x="gender",

            y="Count",

            text="Count"

        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # =============================
    # Heart Score Distribution
    # =============================

    st.subheader("Heart Score Distribution")

    fig = px.histogram(

        df,

        x="heart_score",

        nbins=10

    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # =============================
    # Age vs Heart Score
    # =============================

    st.subheader("Age vs Heart Score")

    fig = px.scatter(

        df,

        x="age",

        y="heart_score",

        color="prediction",

        hover_data=["patient_name"]

    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # =============================
    # Prediction Timeline
    # =============================

    st.subheader("Prediction Timeline")

    df["created_at"] = pd.to_datetime(df["created_at"])

    trend = (

        df.groupby(

            df["created_at"].dt.date

        )

        .size()

        .reset_index(name="Predictions")

    )

    fig = px.line(

        trend,

        x="created_at",

        y="Predictions",

        markers=True

    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # =============================
    # Latest Predictions
    # =============================

    st.subheader("Recent Predictions")

    st.dataframe(

        df.sort_values(

            "created_at",

            ascending=False

        )[

            [

                "patient_name",

                "prediction",

                "heart_score",

                "created_at"

            ]

        ],

        use_container_width=True,

        hide_index=True

    )