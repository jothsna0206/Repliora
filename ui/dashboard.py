
import streamlit as st

from database.customer_service import get_all_customers
from database.ticket_service import get_customer_history


def show_dashboard():

    customer = st.session_state.get("user", {})
    customer_id = customer.get("customer_id")

    st.title(f"Welcome back, {customer.get('name', 'Customer')}!")
    st.caption("Here's an overview of your support activity.")

    if not customer_id:
        st.warning("Please sign in to view your dashboard.")
        return

    try:
        customers = get_all_customers()
        tickets = get_customer_history(customer_id)

    except Exception:
        st.error("Unable to load dashboard information.")
        return

    total_customers = len(customers)
    total_tickets = len(tickets)

    open_tickets = sum(
        (ticket.get("status") or "Open") == "Open"
        for ticket in tickets
    )

    pending_tickets = sum(
        ticket.get("status") == "Pending"
        for ticket in tickets
    )

    resolved_tickets = sum(
        ticket.get("status") == "Resolved"
        for ticket in tickets
    )

    st.markdown("### Support Overview")

    columns = st.columns(4)

    metrics = [
        ("Total Customers", total_customers),
        ("My Tickets", total_tickets),
        ("Open Tickets", open_tickets),
        ("Resolved Tickets", resolved_tickets)
    ]

    for column, (label, value) in zip(columns, metrics):
        with column:
            st.metric(label, value)

    st.markdown("---")
    st.markdown("### Recent Support Activity")

    if tickets:

        recent = tickets[:5]

        st.dataframe(
            [
                {
                    "Ticket ID": f"TK{ticket['ticket_id']}",
                    "Issue": ticket["issue"],
                    "Category": ticket["category"],
                    "Priority": ticket.get("priority") or "Medium",
                    "Status": ticket.get("status") or "Open"
                }
                for ticket in recent
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "You haven't submitted any support tickets yet. "
            "Use Submit Ticket to create your first request."
        )

    st.markdown("### REPLIORA Support Features")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("#### AI Support")
            st.write(
                "Describe your problem and get an AI-generated "
                "support response."
            )

    with col2:
        with st.container(border=True):
            st.markdown("#### Persistent Memory")
            st.write(
                "Relevant previous interactions can help provide "
                "more context-aware support."
            )
