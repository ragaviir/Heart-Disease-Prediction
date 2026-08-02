import streamlit as st

from database.database import (

    get_user_by_email,

    update_password

)


def forgot_password():

    st.title("🔐 Forgot Password")

    email = st.text_input("Registered Email")

    new_password = st.text_input(

        "New Password",

        type="password"

    )

    confirm = st.text_input(

        "Confirm Password",

        type="password"

    )

    if st.button("Reset Password"):

        user = get_user_by_email(email)

        if user is None:

            st.error("Email not found.")

            return

        if new_password != confirm:

            st.error("Passwords do not match.")

            return

        if len(new_password) < 8:

            st.warning("Password should contain at least 8 characters.")

            return

        update_password(

            email,

            new_password

        )

        st.success("Password updated successfully.")
        if st.button("⬅ Back to Login"):
            st.session_state.page = "Login"
            st.rerun()