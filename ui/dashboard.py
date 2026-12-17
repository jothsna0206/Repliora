
import streamlit as st

from database.customer_service import get_all_customers
from database.ticket_service import get_customer_history


def show_dashboard():

    st.markdown(
        '<div class="main-title">Welcome to Repliora👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your intelligent customer support overview.</div>',
        unsafe_allow_html=True
    )

    # Get logged-in customer
    customer = st.session_state.get("user", {})
    customer_id = customer.get("customer_id")

    if not customer_id:
        st.error("Please sign in to view your dashboard.")
        return

    # Fetch data from database
    try:
        customers = get_all_customers()
        tickets = get_customer_history(customer_id)

    except Exception as error:
        st.error(f"Unable to load dashboard data: {error}")
        return

    # Calculate statistics
    total_customers = len(customers)
    total_tickets = len(tickets)

    open_tickets = sum(
        ticket.get("status") == "Open"
        for ticket in tickets
    )

    resolved_tickets = sum(
        ticket.get("status") == "Resolved"
        for ticket in tickets
    )

    # Dashboard statistics
    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("Total Customers", str(total_customers), "Registered customers"),
        ("Total Tickets", str(total_tickets), "Your submitted tickets"),
        ("Open Tickets", str(open_tickets), "Needs attention"),
        ("Resolved Tickets", str(resolved_tickets), "Successfully resolved")
    ]

    for column, metric in zip(
        [col1, col2, col3, col4], metrics
    ):
        with column:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{metric[0]}</div>
                    <div class="metric-value">{metric[1]}</div>
                    <div class="metric-note">{metric[2]}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown(
        '<div class="section-heading">Recent Support Activity</div>',
        unsafe_allow_html=True
    )

    # Show only the logged-in customer's tickets
    if tickets:

        recent_tickets = tickets[:5]

        st.dataframe(
            {
                "Ticket ID": [
                    f"#TK{ticket['ticket_id']}"
                    for ticket in recent_tickets
                ],
                "Issue": [
                    ticket["issue"]
                    for ticket in recent_tickets
                ],
                "Category": [
                    ticket["category"]
                    for ticket in recent_tickets
                ],
                "Status": [
                    ticket.get("status") or "Open"
                    for ticket in recent_tickets
                ]
            },
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("You have not submitted any support tickets yet.")

    st.markdown(
        '<div class="section-heading">Quick Overview</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:
        st.info(
            "💬 AI Support: Customers can submit issues and receive "
            "AI-generated solutions."
        )

    with right:
        st.success(
            "🧠 Hindsight Memory: Returning customers can receive "
            "personalized support using previous interactions."
        )
