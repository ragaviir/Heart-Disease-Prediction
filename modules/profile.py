import streamlit as st
import sqlite3
import pandas as pd


def show_profile():

    st.title("👤 User Profile")

    username = st.session_state.get(
        "username",
        "User"
    )

    user_id = st.session_state.get(
        "user_id",
        0
    )

    conn = sqlite3.connect(
        "heartcare.db"
    )

    try:

        df = pd.read_sql_query(
            """
            SELECT
                prediction,
                probability
            FROM predictions
            WHERE user_id = ?
            """,
            conn,
            params=[user_id]
        )

    except Exception:

        df = pd.DataFrame()

    finally:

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

    st.markdown(
        f"""
        ## ❤️ {username}

        Welcome to **HeartCare AI**.

        Track your heart health predictions,
        analytics, and reports from one place.
        """
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Predictions",
            total_predictions
        )

        st.metric(
            "High Risk Cases",
            high_risk
        )

    with col2:

        st.metric(
            "Low Risk Cases",
            low_risk
        )

        st.metric(
            "Average Risk %",
            avg_probability
        )

    st.divider()

    st.subheader(
        "Account Information"
    )

    profile_df = pd.DataFrame(
        {
            "Field": [
                "Username",
                "User ID",
                "Application",
                "Status"
            ],
            "Value": [
                username,
                user_id,
                "HeartCare AI",
                "Active"
            ]
        }
    )

    st.dataframe(
        profile_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    if total_predictions > 0:

        st.subheader(
            "Prediction Summary"
        )

        summary_df = pd.DataFrame(
            {
                "Metric": [
                    "Total Predictions",
                    "High Risk",
                    "Low Risk",
                    "Average Probability"
                ],
                "Value": [
                    total_predictions,
                    high_risk,
                    low_risk,
                    f"{avg_probability}%"
                ]
            }
        )

        st.table(summary_df)

    st.success(
        "✅ Account Active"
    )