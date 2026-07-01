import streamlit as st
import sqlite3
import pandas as pd


def show_history():

    st.title("📋 Prediction History")

    conn = sqlite3.connect(
        "heartcare.db"
    )

    try:

        df = pd.read_sql_query(
            """
            SELECT
                id,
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

    if df.empty:

        st.info(
            "No prediction history found."
        )

        return

    st.subheader(
        "Prediction Records"
    )

    search = st.text_input(
        "🔍 Search Prediction"
    )

    if search:

        df = df[
            df["prediction"]
            .str.contains(
                search,
                case=False,
                na=False
            )
        ]

    filter_option = st.selectbox(
        "Filter",
        [
            "All",
            "High Risk",
            "Low Risk"
        ]
    )

    if filter_option == "High Risk":

        df = df[
            df["prediction"]
            .str.contains(
                "High",
                na=False
            )
        ]

    elif filter_option == "Low Risk":

        df = df[
            df["prediction"]
            .str.contains(
                "Low",
                na=False
            )
        ]

    if df.empty:

        st.warning(
            "No records match your filter."
        )

        return

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Records",
            len(df)
        )

    with col2:

        st.metric(
            "Highest Risk %",
            round(
                float(
                    df["probability"].max()
                ),
                2
            )
        )

    with col3:

        st.metric(
            "Average Risk %",
            round(
                float(
                    df["probability"].mean()
                ),
                2
            )
        )

    st.divider()

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    csv = df.to_csv(
        index=False
    ).encode(
        "utf-8"
    )

    st.download_button(
        label="⬇ Download CSV",
        data=csv,
        file_name="prediction_history.csv",
        mime="text/csv"
    )

    st.success(
        f"{len(df)} record(s) loaded successfully."
    )