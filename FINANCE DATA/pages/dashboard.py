# pages/dashboard.py

import streamlit as st

from utlis.calculations import (
    calculate_summary,
    calculate_savings,
    monthly_summary,
    today_expense
)

# ---------------------------------
# Check Login
# ---------------------------------
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.switch_page("pages/login.py")

user_id = st.session_state.user_id
username = st.session_state.username

st.set_page_config(
    page_title="Dashboard",
    page_icon="💰",
    layout="wide"
)

st.title("🏦 Personal Finance Dashboard")
st.write(f"### Welcome, **{username}** 👋")

# ---------------------------------
# Summary
# ---------------------------------
summary = calculate_summary(user_id)

balance = summary["balance"]
income = summary["income"]
expense = summary["expense"]

saving = calculate_savings(user_id)

today = today_expense(user_id)

month_income, month_expense = monthly_summary(user_id)

# ---------------------------------
# Cards
# ---------------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Current Balance",
        f"₹ {balance:,.2f}"
    )

with col2:
    st.metric(
        "📈 Total Income",
        f"₹ {income:,.2f}"
    )

with col3:
    st.metric(
        "💸 Total Expense",
        f"₹ {expense:,.2f}"
    )

with col4:
    st.metric(
        "💵 Savings",
        f"₹ {saving:,.2f}"
    )

st.divider()

# ---------------------------------
# Today's Summary
# ---------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.info(f"Today's Expense\n\n₹ {today:,.2f}")

with col2:
    st.success(f"This Month Income\n\n₹ {month_income:,.2f}")

with col3:
    st.error(f"This Month Expense\n\n₹ {month_expense:,.2f}")

st.divider()

# ---------------------------------
# Quick Navigation
# ---------------------------------
st.subheader("Quick Menu")

c1, c2, c3 = st.columns(3)

with c1:

    if st.button(
        "➕ Add Income",
        use_container_width=True
    ):
        st.switch_page("pages/add_income.py")

    if st.button(
        "📜 History",
        use_container_width=True
    ):
        st.switch_page("pages/history.py")


with c2:

    if st.button(
        "➖ Add Expense",
        use_container_width=True
    ):
        st.switch_page("pages/add_expense.py")

    if st.button(
        "📊 Graph Analysis",
        use_container_width=True
    ):
        st.switch_page("pages/graphs .py")


with c3:

    if st.button(
        "👤 Profile",
        use_container_width=True
    ):
        st.switch_page("pages/profile.py")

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

st.caption("Personal Finance Management System using Streamlit & SQLite")