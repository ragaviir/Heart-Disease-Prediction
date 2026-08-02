import streamlit as st
import sqlite3
import hashlib

DATABASE = "database/users.db"


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def settings_page(user):

    st.title("⚙️ Settings")

    tab1, tab2 = st.tabs(["🔒 Change Password", "👤 Update Profile"])

    # --------------------------
    # Change Password
    # --------------------------

    with tab1:

        current = st.text_input(
            "Current Password",
            type="password"
        )

        new = st.text_input(
            "New Password",
            type="password"
        )

        confirm = st.text_input(
            "Confirm Password",
            type="password"
        )

        if st.button("Update Password"):

            conn = sqlite3.connect(DATABASE)

            cursor = conn.cursor()

            cursor.execute(

                """

                SELECT password

                FROM users

                WHERE id=?

                """,

                (user["id"],)

            )

            db_password = cursor.fetchone()[0]

            if hash_password(current) != db_password:

                st.error("Current password is incorrect.")

            elif new != confirm:

                st.error("Passwords do not match.")

            elif len(new) < 8:

                st.warning("Password must contain at least 8 characters.")

            else:

                cursor.execute(

                    """

                    UPDATE users

                    SET password=?

                    WHERE id=?

                    """,

                    (

                        hash_password(new),

                        user["id"]

                    )

                )

                conn.commit()

                st.success("Password Updated Successfully")

            conn.close()

    # --------------------------
    # Update Profile
    # --------------------------

    with tab2:

        fullname = st.text_input(
            "Full Name",
            value=user["fullname"]
        )

        phone = st.text_input(
            "Phone Number",
            value=user["phone"]
        )

        if st.button("Update Profile"):

            conn = sqlite3.connect(DATABASE)

            cursor = conn.cursor()

            cursor.execute(

                """

                UPDATE users

                SET fullname=?,
                    phone=?

                WHERE id=?

                """,

                (

                    fullname,

                    phone,

                    user["id"]

                )

            )

            conn.commit()

            conn.close()

            st.success("Profile Updated Successfully")