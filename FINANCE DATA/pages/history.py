# pages/history.py

import streamlit as st
import pandas as pd

from database.database import (
    get_transactions,
    delete_transaction,
    clear_history
)

# -----------------------------------
# Check Login
# -----------------------------------
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.switch_page("pages/login.py")

user_id = st.session_state.user_id

st.set_page_config(
    page_title="Transaction History",
    page_icon="📜",
    layout="wide"
)

st.title("📜 Transaction History")

# -----------------------------------
# Load Transactions
# -----------------------------------
transactions = get_transactions(user_id)

if len(transactions) == 0:
    st.info("No transactions available.")

else:

    df = pd.DataFrame(
        [dict(row) for row in transactions]
    )

    # -------------------------------
    # Search
    # -------------------------------
    search = st.text_input(
        "🔍 Search Category / Notes"
    )

    if search:

        df = df[
            df["category"].str.contains(
                search,
                case=False,
                na=False
            )
            |
            df["notes"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # -------------------------------
    # Date Filter
    # -------------------------------
    st.subheader("Filter")

    col1, col2 = st.columns(2)

    with col1:

        selected_type = st.selectbox(
            "Transaction Type",
            ["All", "Income", "Expense"]
        )

    with col2:

        selected_month = st.selectbox(
            "Month",
            ["All"] +
            sorted(
                df["date"].str[:7].unique().tolist(),
                reverse=True
            )
        )

    if selected_type != "All":
        df = df[df["type"] == selected_type]

    if selected_month != "All":
        df = df[
            df["date"].str.startswith(selected_month)
        ]

    # -------------------------------
    # Display Table
    # -------------------------------
    st.subheader("Transactions")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # -------------------------------
    # Download CSV
    # -------------------------------
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download CSV",
        csv,
        "transactions.csv",
        "text/csv"
    )

    st.divider()

    # -------------------------------
    # Delete Transaction
    # -------------------------------
    st.subheader("Delete Transaction")

    ids = df["id"].tolist()

    if ids:

        delete_id = st.selectbox(
            "Select Transaction ID",
            ids
        )

        if st.button("🗑 Delete Selected"):

            delete_transaction(delete_id)

            st.success(
                "Transaction deleted successfully."
            )

            st.rerun()

    st.divider()

    # -------------------------------
    # Clear History
    # -------------------------------
    st.subheader("Danger Zone")

    st.warning(
        "This will permanently delete ALL transactions."
    )

    if st.button(
        "🧹 Clear All History",
        type="primary"
    ):

        clear_history(user_id)

        st.success("History Cleared Successfully")

        st.rerun()

# -----------------------------------
# Navigation
# -----------------------------------
st.divider()

c1, c2, c3 = st.columns(3)

with c1:

    if st.button(
        "🏠 Dashboard",
        use_container_width=True
    ):
        st.switch_page("pages/dashboard.py")

with c2:

    if st.button(
        "💰 Add Income",
        use_container_width=True
    ):
        st.switch_page("pages/add_income.py")

with c3:

    if st.button(
        "📊 Graphs",
        use_container_width=True
    ):
        st.switch_page("pages/graphs.py")