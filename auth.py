import streamlit as st
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def login_page():
    st.set_page_config(
        page_title="Student Performance Predictor",
        page_icon="🎓",
        layout="centered"
    )

    st.title("🎓 Student Performance Predictor")
    st.markdown("---")

    tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign Up"])

    with tab1:
        st.subheader("Welcome Back!")
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")

        if st.button("Login", use_container_width=True):
            if not email or not password:
                st.error("Please enter email and password.")
            else:
                try:
                    response = supabase.auth.sign_in_with_password({
                        "email": email,
                        "password": password
                    })
                    st.session_state["user"] = response.user
                    st.session_state["token"] = response.session.access_token
                    st.success("Login successful!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Login failed: {e}")

        st.markdown("---")
        st.markdown("**Forgot your password?**")
        forgot_email = st.text_input("Enter your email to reset password", key="forgot_email")
        if st.button("Send Reset Link", use_container_width=True):
            if not forgot_email:
                st.warning("Please enter your email.")
            else:
                try:
                    supabase.auth.reset_password_email(forgot_email)
                    st.success(f"Password reset link sent to {forgot_email}!")
                except Exception as e:
                    st.error(f"Error: {e}")

    with tab2:
        st.subheader("Create New Account")
        new_email = st.text_input("Email", key="signup_email")
        new_password = st.text_input("Password (min 6 chars)", type="password", key="signup_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="confirm_password")

        if st.button("Sign Up", use_container_width=True):
            if not new_email or not new_password:
                st.error("Please fill in all fields.")
            elif new_password != confirm_password:
                st.error("Passwords do not match!")
            elif len(new_password) < 6:
                st.error("Password must be at least 6 characters.")
            else:
                try:
                    response = supabase.auth.sign_up({
                        "email": new_email,
                        "password": new_password
                    })
                    st.success("Account created! Please check your email to verify.")
                except Exception as e:
                    st.error(f"Sign up failed: {e}")


def logout():
    try:
        supabase.auth.sign_out()
    except:
        pass
    st.session_state.clear()
    st.rerun()