# pages/graphs.py

import streamlit as st

from utlis.graph_utils   import (
    income_expense_chart,
    expense_pie_chart,
    monthly_chart,
    last_30_days_chart,
    last_2_months_chart,
    yearly_chart
)

from utlis.calculations import (
    calculate_summary,
    last_30_days,
    last_2_months,
    last_1_year
)

# -------------------------------------
# Check Login
# -------------------------------------
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.switch_page("pages/login.py")

user_id = st.session_state.user_id

st.set_page_config(
    page_title="Graphs",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Financial Reports & Analytics")

# -------------------------------------
# Summary Cards
# -------------------------------------
summary = calculate_summary(user_id)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Balance",
        f"₹ {summary['balance']:,.2f}"
    )

with col2:
    st.metric(
        "📈 Total Income",
        f"₹ {summary['income']:,.2f}"
    )

with col3:
    st.metric(
        "💸 Total Expense",
        f"₹ {summary['expense']:,.2f}"
    )

st.divider()

# -------------------------------------
# Income vs Expense
# -------------------------------------
st.subheader("📈 Income vs Expense")

fig = income_expense_chart(user_id)

if fig:
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No data available.")

# -------------------------------------
# Monthly Bar Graph
# -------------------------------------
st.subheader("📊 Monthly Income & Expense")

fig = monthly_chart(user_id)

if fig:
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No monthly data available.")

# -------------------------------------
# Expense Pie Chart
# -------------------------------------
st.subheader("🥧 Expense Category Distribution")

fig = expense_pie_chart(user_id)

if fig:
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No expense data available.")

# -------------------------------------
# Last 30 Days
# -------------------------------------
st.subheader("📅 Last 30 Days")

income30, expense30 = last_30_days(user_id)

c1, c2 = st.columns(2)

with c1:
    st.success(f"Income : ₹ {income30:,.2f}")

with c2:
    st.error(f"Expense : ₹ {expense30:,.2f}")

fig = last_30_days_chart(user_id)

if fig:
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -------------------------------------
# Last 2 Months
# -------------------------------------
st.subheader("📆 Last 2 Months")

income2, expense2 = last_2_months(user_id)

c1, c2 = st.columns(2)

with c1:
    st.success(f"Income : ₹ {income2:,.2f}")

with c2:
    st.error(f"Expense : ₹ {expense2:,.2f}")

fig = last_2_months_chart(user_id)

if fig:
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -------------------------------------
# Last 1 Year
# -------------------------------------
st.subheader("📉 Last 1 Year")

incomeY, expenseY = last_1_year(user_id)

c1, c2 = st.columns(2)

with c1:
    st.success(f"Income : ₹ {incomeY:,.2f}")

with c2:
    st.error(f"Expense : ₹ {expenseY:,.2f}")

fig = yearly_chart(user_id)

if fig:
    st.plotly_chart(fig, use_container_width=True)

# -------------------------------------
# Navigation
# -------------------------------------
st.divider()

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
        "👤 Profile",
        use_container_width=True
    ):
        st.switch_page("pages/profile.py")