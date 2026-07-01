import streamlit as st
import sqlite3
import pandas as pd


def show_dashboard():

    st.title("❤️ HeartCare AI Dashboard")

    st.markdown(
        f"""
        ### Welcome, {st.session_state.username}

        AI Powered Heart Disease Prediction System
        """
    )

    conn = sqlite3.connect(
        "heartcare.db"
    )

    try:

        df = pd.read_sql_query(
            """
            SELECT
                prediction,
                probability,
                created_at
            FROM predictions
            WHERE user_id = ?
            ORDER BY id DESC
            """,
            conn,
            params=[
                st.session_state.user_id
            ]
        )

    except Exception as e:

        st.error(
            f"Database Error: {e}"
        )

        conn.close()

        return

    conn.close()

    total_predictions = len(df)

    if total_predictions > 0:

        high_risk = len(
            df[
                df["prediction"]
                .str.contains(
                    "High",
                    na=False
                )
            ]
        )

        low_risk = len(
            df[
                df["prediction"]
                .str.contains(
                    "Low",
                    na=False
                )
            ]
        )

        avg_probability = round(
            df["probability"].mean(),
            2
        )

    else:

        high_risk = 0
        low_risk = 0
        avg_probability = 0

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Predictions",
            total_predictions
        )

    with col2:

        st.metric(
            "High Risk",
            high_risk
        )

    with col3:

        st.metric(
            "Low Risk",
            low_risk
        )

    with col4:

        st.metric(
            "Average Risk %",
            avg_probability
        )

    st.divider()

    st.subheader(
        "Quick Overview"
    )

    if total_predictions == 0:

        st.info(
            "No predictions available yet. Go to Prediction page and create your first prediction."
        )

        return

    st.subheader(
        "Recent Predictions"
    )

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    latest = df.iloc[0]

    st.subheader(
        "Latest Prediction"
    )

    if "High" in latest["prediction"]:

        st.error(
            f"""
            Risk Level: {latest['prediction']}

            Probability: {latest['probability']}%
            """
        )

    else:

        st.success(
            f"""
            Risk Level: {latest['prediction']}

            Probability: {latest['probability']}%
            """
        )