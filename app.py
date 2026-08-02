import streamlit as st
import os

from authentication.auth import (
    login,
    register,
    logout
)

from forgetpassword.forget_password import forgot_password

from appointments.appoinments import appointment_page

from home.home import home_page
from dashboard.dashboard import dashboard_page
from prediction.prediction import prediction_page
from history.history import history_page
from analytics.analytics import analytics_page
from chatbot.chatbot import chatbot_page
from doctor.doctor import doctor_page
from user_profile.profile import profile_page
from settings.settings import settings_page
from admin.admin_dashboard import admin_dashboard# ===============================
# Streamlit Page Config
# ===============================

st.set_page_config(

    page_title="HeartCare AI",

    page_icon="❤️",

    layout="wide"

)

# ===============================
# Load CSS
# ===============================

def load_css():

    with open("styles/style.css") as f:

        st.markdown(

            f"<style>{f.read()}</style>",

            unsafe_allow_html=True

        )

load_css()

# ===============================
# Session State
# ===============================

if "logged_in" not in st.session_state:

    st.session_state.logged_in = False

if "user" not in st.session_state:

    st.session_state.user = None

if "page" not in st.session_state:

    st.session_state.page = "Login"
# ===============================
# Authentication
# ===============================

if not st.session_state.logged_in:

    if st.session_state.page == "Forgot Password":

        forgot_password()

    else:

        menu = st.sidebar.radio(

            "Menu",

            [

                "Login",

                "Register"

            ],

            index=0 if st.session_state.page == "Login" else 1

        )

        if menu == "Login":

            st.session_state.page = "Login"

            login()

        else:

            st.session_state.page = "Register"

            register()
# ===============================
# Main Application
# ===============================

# ===============================
# Main Application
# ===============================

else:

    # -----------------------------
    # Sidebar Logo
    # -----------------------------

    logo_path = "assets/logo.png"

    if os.path.exists(logo_path):

        st.sidebar.image(
            logo_path,
            width=120
        )

    st.sidebar.markdown("## ❤️ HeartCare AI")

    st.sidebar.success(
        f"Welcome\n\n{st.session_state.user['fullname']}"
    )

    # ===============================
    # Navigation Menu
    # ===============================

    menu = [

        "🏠 Home",

        "📊 Dashboard",

        "❤️ Prediction",

        "📜 History",

        "👨‍⚕️ Doctor",

        "👤 Profile",

        "📈 Analytics",

        "📅 Appointments",

        "🤖 AI Assistant",

        "⚙️ Settings"

    ]

    if st.session_state.user.get("role") == "Admin":

        menu.append("🛠 Admin")

    menu.append("🚪 Logout")

    page = st.sidebar.radio(
        "Navigation",
        menu
    )
    # Show Admin only for Admin users


    st.sidebar.markdown("---")

    st.sidebar.caption("HeartCare AI v1.0")

    # ===============================
    # Open Pages
    # ===============================

    if page == "🏠 Home":

        home_page(
            st.session_state.user
        )

    elif page == "📊 Dashboard":

        dashboard_page(
            st.session_state.user["id"]
        )

    elif page == "❤️ Prediction":

        prediction_page(
            st.session_state.user["id"]
        )

    elif page == "📜 History":

        history_page(
            st.session_state.user["id"]
        )

    elif page == "👨‍⚕️ Doctor":

        doctor_page()

        # If your function is doctor_page(user),
        # replace the above with:
        #
        # doctor_page(st.session_state.user)

    elif page == "👤 Profile":

        profile_page(
            st.session_state.user
        )

    elif page == "📈 Analytics":

        analytics_page(
            st.session_state.user
        )

    elif page == "📅 Appointments":

        appointment_page(
            st.session_state.user
        )

    elif page == "🤖 AI Assistant":

        chatbot_page()

    elif page == "⚙️ Settings":

        settings_page(
            st.session_state.user
        )

    elif page == "🛠 Admin":

        admin_dashboard(
            st.session_state.user
        )

    elif page == "🚪 Logout":

        logout()