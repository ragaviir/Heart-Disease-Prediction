import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

DATABASE = "database/users.db"


def analytics_page(user):

    st.title("📈 Health Analytics Dashboard")

    conn = sqlite3.connect(DATABASE)

    df = pd.read_sql_query(
        "SELECT * FROM predictions WHERE user_id=?",
        conn,
        params=(user["id"],)
    )

    conn.close()

    if df.empty:
        st.warning("No prediction history found.")
        return

    st.subheader("📊 Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Predictions", len(df))
    c2.metric("Average Score", round(df["heart_score"].mean(),1))
    c3.metric("Highest Score", df["heart_score"].max())
    c4.metric("Lowest Score", df["heart_score"].min())

    st.divider()

    st.subheader("📉 Heart Score Trend")

    df["created_at"] = pd.to_datetime(df["created_at"])

    trend = df.sort_values("created_at")

    fig = px.line(

        trend,

        x="created_at",

        y="heart_score",

        markers=True,

        title="Heart Health Score Over Time"

    )

    st.plotly_chart(fig,use_container_width=True)

    st.divider()

    st.subheader("🥧 Risk Distribution")

    fig = px.pie(

        df,

        names="prediction",

        hole=.5

    )

    st.plotly_chart(fig,use_container_width=True)

    st.divider()

    st.subheader("👥 Gender Distribution")

    fig = px.bar(

        df.groupby("gender").size().reset_index(name="Count"),

        x="gender",

        y="Count",

        text="Count"

    )

    st.plotly_chart(fig,use_container_width=True)

    st.divider()

    st.subheader("❤️ Heart Score Distribution")

    fig = px.histogram(

        df,

        x="heart_score",

        nbins=10

    )

    st.plotly_chart(fig,use_container_width=True)