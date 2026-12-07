# pages/profile.py

import streamlit as st

from database.database import get_user
from utlis.calculations import calculate_summary

# ------------------------------------
# Check Login
# ------------------------------------
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.switch_page("pages/login.py")

user_id = st.session_state.user_id

st.set_page_config(
    page_title="Profile",
    page_icon="👤",
    layout="wide"
)

st.title("👤 User Profile")

# ------------------------------------
# Get User Information
# ------------------------------------
user = get_user(user_id)

summary = calculate_summary(user_id)

# ------------------------------------
# Profile Information
# ------------------------------------
st.subheader("Personal Information")

col1, col2 = st.columns(2)

with col1:
    st.text_input(
        "Name",
        value=user["name"],
        disabled=True
    )

    st.text_input(
        "Age",
        value=user["age"],
        disabled=True
    )

with col2:
    st.text_input(
        "Gender",
        value=user["gender"],
        disabled=True
    )

    st.text_input(
        "Gmail",
        value=user["gmail"],
        disabled=True
    )

st.divider()

# ------------------------------------
# Financial Summary
# ------------------------------------
st.subheader("Financial Summary")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "💰 Balance",
        f"₹ {summary['balance']:,.2f}"
    )

with c2:
    st.metric(
        "📈 Income",
        f"₹ {summary['income']:,.2f}"
    )

with c3:
    st.metric(
        "💸 Expense",
        f"₹ {summary['expense']:,.2f}"
    )

st.divider()

# ------------------------------------
# Logout
# ------------------------------------
if st.button(
    "🚪 Logout",
    use_container_width=True
):

    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.username = ""

    st.success("Logged out successfully.")

    st.switch_page("pages/login.py")

st.divider()

# ------------------------------------
# Navigation
# ------------------------------------
col1, col2, col3 = st.columns(3)

with col1:

    if st.button(
        "🏠 Dashboard",
        use_container_width=True
    ):
        st.switch_page("pages/dashboard.py")

with col2:

    if st.button(
        "📜 History",
        use_container_width=True
    ):
        st.switch_page("pages/history.py")

with col3:

    if st.button(
        "📊 Graphs",
        use_container_width=True
    ):
        st.switch_page("pages/graphs.py")