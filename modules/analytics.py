import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px


def show_analytics():

    st.title("📈 Analytics Dashboard")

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
            ORDER BY id ASC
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

    if df.empty:

        st.info(
            "No analytics data available."
        )

        return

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

    total_predictions = len(df)

    avg_probability = round(
        float(
            df["probability"].mean()
        ),
        2
    )

    max_probability = round(
        float(
            df["probability"].max()
        ),
        2
    )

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
            "Average %",
            avg_probability
        )

    st.divider()

    # ------------------------
    # PIE CHART
    # ------------------------

    st.subheader(
        "Risk Distribution"
    )

    pie_df = pd.DataFrame(
        {
            "Category": [
                "High Risk",
                "Low Risk"
            ],
            "Count": [
                high_risk,
                low_risk
            ]
        }
    )

    fig_pie = px.pie(
        pie_df,
        values="Count",
        names="Category",
        hole=0.4,
        title="High Risk vs Low Risk"
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True
    )

    st.divider()

    # ------------------------
    # TREND CHART
    # ------------------------

    st.subheader(
        "Risk Probability Trend"
    )

    try:

        df["created_at"] = pd.to_datetime(
            df["created_at"],
            errors="coerce"
        )

        trend_df = df.dropna(
            subset=["created_at"]
        )

        if not trend_df.empty:

            fig_line = px.line(
                trend_df,
                x="created_at",
                y="probability",
                markers=True,
                title="Probability Trend"
            )

            st.plotly_chart(
                fig_line,
                use_container_width=True
            )

    except Exception:

        st.warning(
            "Unable to generate trend chart."
        )

    st.divider()

    # ------------------------
    # BAR CHART
    # ------------------------

    st.subheader(
        "Risk Comparison"
    )

    fig_bar = px.bar(
        pie_df,
        x="Category",
        y="Count",
        title="High Risk vs Low Risk"
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )

    st.divider()

    # ------------------------
    # STATISTICS
    # ------------------------

    st.subheader(
        "Statistics"
    )

    stat1, stat2 = st.columns(2)

    with stat1:

        st.metric(
            "Highest Probability %",
            max_probability
        )

    with stat2:

        st.metric(
            "Average Probability %",
            avg_probability
        )

    st.divider()

    # ------------------------
    # RAW DATA
    # ------------------------

    st.subheader(
        "Analytics Data"
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )