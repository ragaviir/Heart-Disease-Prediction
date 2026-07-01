import streamlit as st
import joblib

from auth import register_user, login_user
from database import create_tables

from modules.dashboard import show_dashboard
from modules.prediction import show_prediction
from modules.history import show_history
from modules.analytics import show_analytics
from modules.profile import show_profile

st.set_page_config(
    page_title="HeartCare AI",
    page_icon="❤️",
    layout="wide"
)
def load_css():

    with open("styles.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()


create_tables()

# Load Model
try:
    model = joblib.load("models/heart_model.pkl")
    scaler = joblib.load("models/scaler.pkl")
except:
    model = None
    scaler = None

# Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = ""

# ------------------
# LOGIN
# ------------------

if not st.session_state.logged_in:

    option = st.sidebar.selectbox(
        "Menu",
        ["Login", "Register"]
    )

    if option == "Login":

        st.title("❤️ HeartCare AI Login")

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            user = login_user(
                email,
                password
            )

            if user:

                st.session_state.logged_in = True
                st.session_state.user_id = user[0]
                st.session_state.username = user[1]

                st.rerun()

            else:

                st.error(
                    "Invalid Credentials"
                )

    else:

        st.title(
            "❤️ Register"
        )

        username = st.text_input(
            "Username"
        )

        email = st.text_input(
            "Email"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button(
            "Register"
        ):

            success = register_user(
                username,
                email,
                password
                )
            if success:
                st.success(
                    "Account Created Successfully"
                    )
            else:
                st.error(
                    "Email already exists"
                    )

# ------------------
# MAIN APP
# ------------------
# ------------------
# MAIN APP
# ------------------

else:

    # Sidebar Logo / Title
    st.sidebar.markdown(
        """
        ## ❤️ HeartCare AI
        ---
        """
    )

    # Navigation Menu
    page = st.sidebar.radio(

        "Navigation",

        [

            "Dashboard",
            "Prediction",
            "History",
            "Analytics",
            "Profile",
            "Logout"

        ]

    )

    if page == "Dashboard":

        show_dashboard()

    elif page == "Prediction":

        show_prediction(
            model,
            scaler
        )

    elif page == "History":

        show_history()

    elif page == "Analytics":

        show_analytics()

    elif page == "Profile":

        show_profile()

    elif page == "Logout":

        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = ""

        st.rerun()