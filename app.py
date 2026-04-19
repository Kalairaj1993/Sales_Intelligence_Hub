import streamlit as st
from auth import login_page, logout
from dashboard import show_dashboard

st.set_page_config(page_title="Sales Intelligence Hub", layout="wide")

# Session initialization
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# If NOT logged in → show login page
if not st.session_state.logged_in:
    login_page()
else:
    # Sidebar
    st.sidebar.title("Menu")
    st.sidebar.write(f"Role: {st.session_state.role}")

    show_dashboard()