import streamlit as st
from pathlib import Path

from ui.login import show_login
from ui.dashboard import show_dashboard
from ui.chat import show_chat
from ui.ticket_form import show_ticket_form
from ui.ticket_history import show_ticket_history
from ui.memory_dashboard import show_memory_dashboard


st.set_page_config(
    page_title="Repliora",
    page_icon="R",
    layout="wide",
    initial_sidebar_state="expanded"
)

css_path = Path(__file__).parent / "assets" / "style.css"

if css_path.exists():
    with open(css_path, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = {}

if "active_page" not in st.session_state:
    st.session_state.active_page = "Dashboard"


def nav_item(label, page):

    active = st.session_state.active_page == page

    if st.button(
        label,
        key=f"navigation_{page}",
        use_container_width=True,
        type="primary" if active else "secondary"
    ):
        st.session_state.active_page = page
        st.rerun()

if not st.session_state.logged_in:

    show_login()

else:

    with st.sidebar:

        # Application branding
        st.markdown("# Repliora")
        st.caption("Intelligent Customer Support")

        st.divider()

        # Overview navigation
        st.markdown("##### OVERVIEW")

        nav_item("🏠  Dashboard", "Dashboard")
        nav_item("📊  Overall Report", "Overall Report")

        st.divider()

        # Customer support navigation
        st.markdown("##### CUSTOMER SUPPORT")

        nav_item("💬  AI Support Chat", "AI Support Chat")
        nav_item("🎫  Submit Ticket", "Submit Ticket")
        nav_item("📋  Ticket History", "Ticket History")
        nav_item("🧠  Memory Dashboard", "Memory Dashboard")

        # Space before customer profile
        st.markdown(
            "<div style='height:10vh;'></div>",
            unsafe_allow_html=True
        )

        st.divider()

        # Customer information
        user = st.session_state.get("user", {})

        st.markdown("### 👤 Customer")
        st.markdown(f"**{user.get('name', 'Customer')}**")
        st.caption(user.get("email", ""))

        st.divider()

        # Logout button
        if st.button(
            "↪  Log out",
            key="logout_button",
            use_container_width=True
        ):

            st.session_state.logged_in = False
            st.session_state.user = {}
            st.session_state.active_page = "Dashboard"

            st.rerun()

    page = st.session_state.active_page

    if page == "Dashboard":

        show_dashboard()

    elif page == "Overall Report":

        st.title("📊 Overall Report")
        st.caption("Customer support performance overview.")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Tickets", "536")
        col2.metric("Resolution Rate", "92%")
        col3.metric("Customer Satisfaction", "96%")

        st.info(
            "Detailed support analytics will be connected "
            "during backend integration."
        )

    elif page == "AI Support Chat":

        show_chat()

    elif page == "Submit Ticket":

        show_ticket_form()

    elif page == "Ticket History":

        show_ticket_history()

    elif page == "Memory Dashboard":

        show_memory_dashboard()