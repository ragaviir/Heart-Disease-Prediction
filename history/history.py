import streamlit as st
import sqlite3
import pandas as pd

DATABASE = "database/users.db"


def history_page(user_id):

    conn = sqlite3.connect(DATABASE)

    query = """
    SELECT
        id,
        patient_name,
        age,
        gender,
        prediction,
        heart_score,
        probability,
        created_at
    FROM predictions
    WHERE user_id = ?
    ORDER BY created_at DESC
    """

    df = pd.read_sql_query(query, conn, params=(user_id,))

    conn.close()

    st.title("📜 Patient History")

    if df.empty:
        st.info("No patient history found.")
        return

    # -----------------------
    # Search
    # -----------------------

    search = st.text_input(
        "🔍 Search Patient"
    )

    if search:

        df = df[
            df["patient_name"]
            .str.contains(search, case=False, na=False)
        ]

    # -----------------------
    # Dashboard Metrics
    # -----------------------

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Predictions",
        len(df)
    )

    c2.metric(
        "Average Heart Score",
        round(df["heart_score"].mean(), 1)
    )

    c3.metric(
        "High Risk",
        len(df[df["prediction"] == "High Risk"])
    )

    st.divider()

    # -----------------------
    # Data Table
    # -----------------------

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # -----------------------
    # Export CSV
    # -----------------------

    csv = df.to_csv(index=False)

    st.download_button(
        "📥 Download CSV",
        csv,
        "Patient_History.csv",
        "text/csv"
    )

    # -----------------------
    # Delete Record
    # -----------------------

    st.subheader("🗑 Delete Record")

    record = st.selectbox(
        "Select Record ID",
        df["id"]
    )

    if st.button("Delete"):

        conn = sqlite3.connect(DATABASE)

        cur = conn.cursor()

        cur.execute(
            "DELETE FROM predictions WHERE id=?",
            (int(record),)
        )

        conn.commit()

        conn.close()

        st.success("Record Deleted Successfully!")

        st.rerun()