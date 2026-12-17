
import streamlit as st
import pandas as pd


def show_ticket_history():

    st.title("🎫 Ticket History")
    st.caption("Track and manage your previous support requests.")

    # Sample tickets for preview
    if "tickets" not in st.session_state:
        st.session_state.tickets = [
            {
                "Ticket ID": "TK1001",
                "Customer": "Rahul",
                "Email": "rahul@gmail.com",
                "Issue": "Unable to login",
                "Category": "Technical",
                "Priority": "High",
                "Description": "Unable to access my account.",
                "Status": "Open"
            },
            {
                "Ticket ID": "TK1002",
                "Customer": "Priya",
                "Email": "priya@gmail.com",
                "Issue": "Payment failed",
                "Category": "Billing",
                "Priority": "Medium",
                "Description": "Payment was deducted but order was not confirmed.",
                "Status": "Resolved"
            },
            {
                "Ticket ID": "TK1003",
                "Customer": "Arun",
                "Email": "arun@gmail.com",
                "Issue": "OTP not received",
                "Category": "Account",
                "Priority": "Urgent",
                "Description": "I am not receiving the login OTP.",
                "Status": "Pending"
            }
        ]

    tickets = st.session_state.tickets

    # Statistics
    total = len(tickets)
    open_count = sum(t["Status"] == "Open" for t in tickets)
    pending_count = sum(t["Status"] == "Pending" for t in tickets)
    resolved_count = sum(t["Status"] == "Resolved" for t in tickets)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", total)
    col2.metric("Open", open_count)
    col3.metric("Pending", pending_count)
    col4.metric("Resolved", resolved_count)

    st.markdown("---")

    # Search and filter
    st.subheader("All Support Tickets")

    col1, col2 = st.columns([2, 1])

    with col1:
        search = st.text_input(
            "🔍 Search tickets",
            placeholder="Search by ticket ID or issue..."
        )

    with col2:
        status_filter = st.selectbox(
            "Filter by Status",
            ["All", "Open", "Pending", "Resolved"]
        )

    filtered_tickets = tickets

    if search:
        filtered_tickets = [
            t for t in filtered_tickets
            if search.lower() in t["Ticket ID"].lower()
            or search.lower() in t["Issue"].lower()
        ]

    if status_filter != "All":
        filtered_tickets = [
            t for t in filtered_tickets
            if t["Status"] == status_filter
        ]

    if filtered_tickets:

        df = pd.DataFrame([
            {
                "Ticket ID": t["Ticket ID"],
                "Issue": t["Issue"],
                "Category": t["Category"],
                "Priority": t["Priority"],
                "Status": t["Status"]
            }
            for t in filtered_tickets
        ])

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Ticket Details")

        for ticket in filtered_tickets:
            with st.expander(
                f'{ticket["Ticket ID"]} - {ticket["Issue"]}'
            ):
                st.write("**Customer:**", ticket["Customer"])
                st.write("**Email:**", ticket["Email"])
                st.write("**Category:**", ticket["Category"])
                st.write("**Priority:**", ticket["Priority"])
                st.write("**Status:**", ticket["Status"])
                st.write("**Description:**", ticket["Description"])

    else:
        st.info("No tickets found.")
