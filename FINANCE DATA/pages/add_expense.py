# pages/add_expense.py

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
    page_title="Add Expense",
    page_icon="💸",
    layout="wide"
)

st.title("💸 Add Expense")

# -------------------------------
# Expense Form
# -------------------------------
with st.form("expense_form"):

    category = st.selectbox(
        "Expense Category",
        [
            "Food",
            "Groceries",
            "Rent",
            "Electricity",
            "Water",
            "Internet",
            "Mobile Recharge",
            "Shopping",
            "Travel",
            "Fuel",
            "Medical",
            "Education",
            "Entertainment",
            "Insurance",
            "Other"
        ]
    )

    payment = st.selectbox(
        "Payment Method",
        [
            "Cash",
            "UPI",
            "Debit Card",
            "Credit Card",
            "Bank Transfer"
        ]
    )

    amount = st.number_input(
        "Expense Amount (₹)",
        min_value=0.0,
        step=100.0,
        format="%.2f"
    )

    notes = st.text_area("Notes (Optional)")

    submitted = st.form_submit_button("💾 Save Expense")

    if submitted:

        if amount <= 0:
            st.error("Amount must be greater than zero.")

        else:

            final_notes = f"Payment: {payment}"

            if notes.strip():
                final_notes += f"\n{notes}"

            add_transaction(
                user_id=user_id,
                trans_type="Expense",
                category=category,
                amount=amount,
                notes=final_notes
            )

            st.success("✅ Expense added successfully!")

# -------------------------------
# Navigation
# -------------------------------
st.divider()

col1, col2, col3 = st.columns(3)

with col1:

    if st.button("🏠 Dashboard", use_container_width=True):
        st.switch_page("pages/dashboard.py")

with col2:

    if st.button("💰 Add Income", use_container_width=True):
        st.switch_page("pages/add_income.py")

with col3:

    if st.button("📜 History", use_container_width=True):
        st.switch_page("pages/history.py")