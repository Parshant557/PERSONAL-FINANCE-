# pages/login.py

import streamlit as st

from database.database import register_user, login_user
from utlis.auth import (
    hash_password,
    verify_password,
    validate_password,
    validate_username,
    validate_email
)


# -----------------------------
# Session
# -----------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = ""


st.title("💰 Personal Finance Management")

menu = st.sidebar.radio(
    "Select",
    ["Login", "Register"]
)


# =====================================================
# REGISTER
# =====================================================
if menu == "Register":

    st.subheader("Create New Account")

    name = st.text_input("Full Name")

    age = st.number_input(
        "Age",
        min_value=10,
        max_value=100,
        value=18
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

    gmail = st.text_input("Gmail (Optional)")

    password = st.text_input(
        "Password",
        type="password"
    )

    confirm = st.text_input(
        "Confirm Password",
        type="password"
    )

    if st.button("Register"):

        valid, message = validate_username(name)

        if not valid:
            st.error(message)
            st.stop()

        valid, message = validate_email(gmail)

        if not valid:
            st.error(message)
            st.stop()

        valid, message = validate_password(password)

        if not valid:
            st.error(message)
            st.stop()

        if password != confirm:
            st.error("Passwords do not match.")
            st.stop()

        hashed = hash_password(password)

        register_user(
            name,
            age,
            gender,
            gmail,
            hashed
        )

        st.success("Registration Successful!")
        st.info("Please login using your credentials.")


# =====================================================
# LOGIN
# =====================================================
else:

    st.subheader("Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        user = login_user(username)

        if user is None:
            st.error("User not found.")

        else:

            if verify_password(
                password,
                user["password"]
            ):

                st.session_state.logged_in = True
                st.session_state.user_id = user["id"]
                st.session_state.username = user["name"]

                st.success("Login Successful!")

                st.switch_page(
                    "pages/dashboard.py"
                )

            else:
                st.error("Incorrect Password")