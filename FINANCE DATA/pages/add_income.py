# pages/add_income.py

import streamlit as st
from database.database import add_transaction

# -------------------------------
# Check Login
# -------------------------------
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.switch_page("pages/login.py")

user_id = st.session_state.user_id

st.set_page_config(
    page_title="Add Income",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Add Income")

# -------------------------------
# Income Form
# -------------------------------
with st.form("income_form"):

    category = st.selectbox(
        "Income Source",
        [
            "Salary",
            "Business",
            "Freelancing",
            "Investment",
            "Interest",
            "Bonus",
            "Gift",
            "Other"
        ]
    )

    amount = st.number_input(
        "Income Amount (₹)",
        min_value=0.0,
        step=100.0,
        format="%.2f"
    )

    notes = st.text_area(
        "Notes (Optional)"
    )

    submitted = st.form_submit_button("💾 Save Income")

    if submitted:

        if amount <= 0:
            st.error("Amount must be greater than zero.")

        else:

            add_transaction(
                user_id=user_id,
                trans_type="Income",
                category=category,
                amount=amount,
                notes=notes
            )

            st.success("✅ Income added successfully!")

# -------------------------------
# Navigation
# -------------------------------
st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🏠 Dashboard", use_container_width=True):
        st.switch_page("pages/dashboard.py")

with col2:
    if st.button("💸 Add Expense", use_container_width=True):
        st.switch_page("pages/add_expense.py")

with col3:
    if st.button("📜 History", use_container_width=True):
        st.switch_page("pages/history.py")