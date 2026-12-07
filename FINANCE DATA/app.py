# app.py

import streamlit as st
from pathlib import Path
from database.database import create_tables

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Personal Finance Management System",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Create Database
# -----------------------------
create_tables()

# -----------------------------
# Load CSS
# -----------------------------
css_file = Path("assets/style.css")

if css_file.exists():
    with open(css_file) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# -----------------------------
# Session Variables
# -----------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = ""

# -----------------------------
# Home
# -----------------------------
st.title("💰 Personal Finance Management System")

st.markdown("""
### Welcome!

This application helps you:

- 💰 Track Income
- 💸 Track Expenses
- 📜 View Transaction History
- 📊 Analyze Financial Graphs
- 👤 Manage Your Profile

Click the button below to continue.
""")

# -----------------------------
# Navigation
# -----------------------------
import os

print("Current directory:", os.getcwd())
print("Files:", os.listdir())
print("Pages:", os.listdir("pages"))


if st.button("🚀 Open Application", use_container_width=True):
    st.switch_page(Path("pages/login.py"))

st.divider()


