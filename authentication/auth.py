import re
import streamlit as st

from database.database import (
    register_user,
    login_user
)

# ======================================
# Email Validation
# ======================================

def valid_email(email):

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    return re.match(pattern, email)


# ======================================
# Password Validation
# ======================================

def strong_password(password):

    if len(password) < 8:
        return False

    if not any(c.isupper() for c in password):
        return False

    if not any(c.islower() for c in password):
        return False

    if not any(c.isdigit() for c in password):
        return False

    return True


# ======================================
# Register Page
# ======================================

def register():

    st.title("📝 Create Account")

    with st.form("register_form"):

        fullname = st.text_input(
            "Full Name",
            key="reg_fullname"
        )

        email = st.text_input(
            "Email",
            key="reg_email"
        )

        phone = st.text_input(
            "Phone Number",
            key="reg_phone"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="reg_password"
        )

        confirm = st.text_input(
            "Confirm Password",
            type="password",
            key="reg_confirm"
        )

        submit = st.form_submit_button(
            "Register",
            use_container_width=True
        )

    if submit:

        fullname = fullname.strip()
        email = email.strip()
        phone = phone.strip()

        if fullname == "":
            st.warning("Please enter your full name.")
            return

        if email == "":
            st.warning("Please enter your email.")
            return

        if phone == "":
            st.warning("Please enter your phone number.")
            return

        if password == "":
            st.warning("Please enter your password.")
            return

        if confirm == "":
            st.warning("Please confirm your password.")
            return

        if not valid_email(email):
            st.error("Invalid email address.")
            return

        if not strong_password(password):
            st.error(
                "Password must contain at least:\n"
                "- 8 characters\n"
                "- One uppercase letter\n"
                "- One lowercase letter\n"
                "- One number"
            )
            return

        if password != confirm:
            st.error("Passwords do not match.")
            return

        success = register_user(
            fullname,
            email,
            phone,
            password
        )

        if success:

            st.success("✅ Registration Successful!")

            st.info("Please login using your email and password.")

        else:

            st.error("Email already exists.")


# ======================================
# Login Page
# ======================================

def login():

    st.title("❤️ HeartCare AI")

    with st.form("login_form"):

        email = st.text_input(
            "Email",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        submit = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if submit:

        if email.strip() == "":
            st.warning("Please enter your email.")
            return

        if password == "":
            st.warning("Please enter your password.")
            return

        user = login_user(
            email.strip(),
            password
        )

        if user:

            st.session_state.logged_in = True
            st.session_state.user = dict(user)

            st.success(
                f"Welcome {user['fullname']}!"
            )

            st.rerun()

        else:

            st.error("Invalid Email or Password")

    if st.button(
        "🔑 Forgot Password?",
        key="forgot_btn"
    ):

        st.session_state.page = "Forgot Password"

        st.rerun()


# ======================================
# Logout
# ======================================

def logout():

    st.session_state.logged_in = False

    st.session_state.user = None

    st.session_state.page = "Login"

    st.success("👋 Logged out successfully!")

    st.rerun()