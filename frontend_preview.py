
import streamlit as st
from pathlib import Path
import html
import logging
import pandas as pd
import altair as alt

from ui.login import show_login
from ui.dashboard import show_dashboard
from ui.chat import show_chat
from ui.ticket_form import show_ticket_form
from ui.ticket_history import show_ticket_history
from ui.memory_dashboard import show_memory_dashboard

from database.customer_service import get_all_customers
from database.ticket_service import get_customer_history


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="REPLIORA | Intelligent Support",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# LOAD CUSTOM CSS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
CSS_PATH = BASE_DIR / "assets" / "style.css"

if CSS_PATH.exists():
    css_content = CSS_PATH.read_text(encoding="utf-8")
    st.html(f"<style>{css_content}</style>")
else:
    st.warning("Custom stylesheet not found.")


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "logged_in": False,
    "user": {},
    "active_page": "Dashboard",
    "messages": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# NAVIGATION
# ==========================================

def nav_item(label, page):

    active = st.session_state.active_page == page

    if st.button(
        label,
        key=f"navigation_{page}",
        width="stretch",
        type="primary" if active else "secondary"
    ):
        st.session_state.active_page = page
        st.rerun()


# ==========================================
# OVERALL REPORT
# ==========================================

def show_overall_report():

    st.title("Overall Report")

    st.caption(
        "Live customer support performance from the REPLIORA database."
    )


    try:

        # ----------------------------------
        # FETCH CUSTOMERS AND TICKETS
        # ----------------------------------

        customers = get_all_customers() or []

        all_tickets = []

        for customer in customers:

            customer_id = customer.get("customer_id")

            if customer_id is None:
                continue

            tickets = get_customer_history(customer_id)

            if tickets:
                all_tickets.extend(tickets)

        # ----------------------------------
        # CALCULATE TICKET STATISTICS
        # ----------------------------------

        total_customers = len(customers)
        total_tickets = len(all_tickets)

        open_tickets = 0
        pending_tickets = 0
        resolved_tickets = 0

        for ticket in all_tickets:

            status = str(
                ticket.get("status") or "Open"
            ).strip().lower()

            if status in ("resolved", "closed", "completed"):
                resolved_tickets += 1

            elif status in (
                "pending",
                "in progress",
                "in_progress"
            ):
                pending_tickets += 1

            else:
                open_tickets += 1

        resolution_rate = (
            resolved_tickets / total_tickets * 100
            if total_tickets else 0
        )

        # ----------------------------------
        # SUPPORT OVERVIEW
        # ----------------------------------

        st.divider()

        st.subheader("Support Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Customers",
                total_customers
            )

        with col2:
            st.metric(
                "Total Tickets",
                total_tickets
            )

        with col3:
            st.metric(
                "Resolution Rate",
                f"{resolution_rate:.1f}%"
            )

        # ----------------------------------
        # TICKET STATUS
        # ----------------------------------

        st.subheader("Ticket Status")

        col4, col5, col6 = st.columns(3)

        with col4:
            st.metric("Open Tickets", open_tickets)

        with col5:
            st.metric("Pending Tickets", pending_tickets)

        with col6:
            st.metric("Resolved Tickets", resolved_tickets)

        st.divider()

        # ----------------------------------
        # TICKET DISTRIBUTION
        # ----------------------------------

        st.subheader("Ticket Distribution")

        st.caption(
            "A breakdown of support requests by their current status."
        )

        if total_tickets > 0:

            chart_data = pd.DataFrame({
                "Status": [
                    "Open",
                    "Pending",
                    "Resolved"
                ],
                "Tickets": [
                    open_tickets,
                    pending_tickets,
                    resolved_tickets
                ]
            })

            chart = (
                alt.Chart(chart_data)
                .mark_bar(
                    cornerRadiusTopLeft=8,
                    cornerRadiusTopRight=8,
                    size=65,
                    color="#7652D5"
                )
                .encode(
                    x=alt.X(
                        "Status:N",
                        title=None,
                        sort=[
                            "Open",
                            "Pending",
                            "Resolved"
                        ],
                        axis=alt.Axis(
                            labelColor="#352B4A",
                            labelFontSize=13,
                            labelAngle=0,
                            ticks=False,
                            domain=False
                        )
                    ),
                    y=alt.Y(
                        "Tickets:Q",
                        title="Number of Tickets",
                        scale=alt.Scale(domainMin=0),
                        axis=alt.Axis(
                            labelColor="#625B70",
                            titleColor="#352B4A",
                            gridColor="#EAE5F2",
                            tickMinStep=1
                        )
                    ),
                    tooltip=[
                        alt.Tooltip(
                            "Status:N",
                            title="Ticket Status"
                        ),
                        alt.Tooltip(
                            "Tickets:Q",
                            title="Number of Tickets"
                        )
                    ]
                )
                .properties(
                    height=320,
                    background="#FFFFFF"
                )
                .configure_view(
                    strokeWidth=0,
                    fill="#FFFFFF"
                )
                .configure_axis(
                    labelFont="Arial",
                    titleFont="Arial",
                    titleFontSize=13
                )
            )

            st.altair_chart(
                chart,
                width="stretch",
                theme=None
            )

        else:

            st.info(
                "No support tickets available to display yet."
            )

        st.divider()

        # ----------------------------------
        # RECENT SUPPORT ACTIVITY
        # ----------------------------------

        st.subheader("Recent Support Activity")

        if all_tickets:

            recent_tickets = all_tickets[-10:][::-1]

            display_data = []

            for ticket in recent_tickets:

                display_data.append({
                    "Ticket ID": ticket.get(
                        "ticket_id", "N/A"
                    ),
                    "Issue": ticket.get(
                        "issue", "N/A"
                    ),
                    "Category": ticket.get(
                        "category", "N/A"
                    ),
                    "Priority": ticket.get(
                        "priority", "Medium"
                    ),
                    "Status": ticket.get(
                        "status", "Open"
                    )
                })

            st.dataframe(
                pd.DataFrame(display_data),
                width="stretch",
                hide_index=True
            )

        else:

            st.info(
                "No recent support activity available."
            )

        st.caption(
            "Statistics are calculated from the current SQLite database."
        )

    except Exception:

        logging.exception(
            "Failed to load Overall Report"
        )

        st.error(
            "Unable to load report data. "
            "Please check the database service and try again."
        )


# ==========================================
# LOGIN PAGE
# ==========================================

if not st.session_state.logged_in:

    show_login()


# ==========================================
# MAIN APPLICATION
# ==========================================

else:

    user = st.session_state.get("user", {})

    customer_name = html.escape(
        str(user.get("name") or "Customer")
    )

    customer_email = html.escape(
        str(user.get("email") or "")
    )

    # ======================================
    # SIDEBAR
    # ======================================

    with st.sidebar:

        # ----------------------------------
        # BRANDING
        # ----------------------------------

        st.html("""
        <div class="repliora-brand">
            <div class="repliora-symbol">✦</div>

            <div class="repliora-brand-text">
                <div class="repliora-name">
                    REPLIORA
                </div>

                <div class="repliora-subtitle">
                    Intelligent Customer Support
                </div>
            </div>
        </div>
        """)

        st.divider()

        # ----------------------------------
        # OVERVIEW
        # ----------------------------------

        st.markdown(
            '<div class="sidebar-section">OVERVIEW</div>',
            unsafe_allow_html=True
        )

        nav_item("🏠  Dashboard", "Dashboard")
        nav_item("📊  Overall Report", "Overall Report")

        st.divider()

        # ----------------------------------
        # CUSTOMER SUPPORT
        # ----------------------------------

        st.markdown(
            '<div class="sidebar-section">CUSTOMER SUPPORT</div>',
            unsafe_allow_html=True
        )

        nav_item("💬  AI Support Chat", "AI Support Chat")
        nav_item("🎫  Submit Ticket", "Submit Ticket")
        nav_item("📋  Ticket History", "Ticket History")
        nav_item("🧠  Memory Dashboard", "Memory Dashboard")

        st.divider()

        # ----------------------------------
        # CUSTOMER PROFILE
        # ----------------------------------

        profile_html = f"""
        <div class="profile-card">

            <div class="profile-top">

                <div class="profile-avatar">
                    👤
                </div>

                <div class="profile-info">

                    <div class="profile-name">
                        {customer_name}
                    </div>

                    <div class="profile-role">
                        REPLIORA Customer
                    </div>

                </div>

            </div>

            <div class="profile-email">
                {customer_email}
            </div>

            <div class="profile-status">
                <span class="online-dot"></span>
                Account active
            </div>

        </div>
        """

        st.html(profile_html)

        # ----------------------------------
        # LOGOUT
        # ----------------------------------

        if st.button(
            "↪  Log Out",
            key="logout_button",
            width="stretch",
            type="primary"
        ):

            st.session_state.logged_in = False
            st.session_state.user = {}
            st.session_state.active_page = "Dashboard"
            st.session_state.messages = []

            st.rerun()


    # ======================================
    # PAGE ROUTING
    # ======================================

    page = st.session_state.active_page

    if page == "Dashboard":

        show_dashboard()

    elif page == "Overall Report":

        show_overall_report()

    elif page == "AI Support Chat":

        show_chat()

    elif page == "Submit Ticket":

        show_ticket_form()

    elif page == "Ticket History":

        show_ticket_history()

    elif page == "Memory Dashboard":

        show_memory_dashboard()
