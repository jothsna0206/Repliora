
import streamlit as st
import pandas as pd

from database.ticket_service import (
    get_customer_history,
    update_ticket_status,
    update_ticket_resolution
)


def show_ticket_history():

    st.title("🎫 Ticket History")
    st.caption("Track and manage your previous support requests.")

    # Get logged-in customer
    customer = st.session_state.get("user", {})
    customer_id = customer.get("customer_id")

    if not customer_id:
        st.error("Please sign in to view your ticket history.")
        return

    # Fetch tickets from SQLite database
    try:
        db_tickets = get_customer_history(customer_id)

    except Exception as error:
        st.error(f"Unable to load ticket history: {error}")
        return

    # Convert database records into frontend format
    tickets = []

    for ticket in db_tickets:
        tickets.append({
            "Database ID": ticket["ticket_id"],
            "Ticket ID": f"TK{ticket['ticket_id']}",
            "Customer": customer.get("name", ""),
            "Email": customer.get("email", ""),
            "Issue": ticket["issue"],
            "Category": ticket["category"],
            "Priority": ticket.get("priority") or "Medium",
            "Description": ticket.get("description") or "",
            "Status": ticket.get("status") or "Open",
            "AI Response": ticket.get("ai_response") or "Not answered yet",
            "Resolution": ticket.get("resolution") or "",
            "Created At": ticket.get("created_at", "")
        })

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

    # Display ticket table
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
                st.write("**Description:**", ticket["Description"])
                st.write("**Created At:**", ticket["Created At"])

                st.markdown("#### AI Response")
                st.info(ticket["AI Response"])

                st.markdown("#### Update Ticket")

                with st.form(f"update_ticket_{ticket['Database ID']}"):

                    new_status = st.selectbox(
                        "Ticket Status",
                        ["Open", "Pending", "Resolved"],
                        index=["Open", "Pending", "Resolved"].index(
                            ticket["Status"]
                        )
                    )

                    new_resolution = st.text_area(
                        "Resolution Details",
                        value=ticket["Resolution"],
                        placeholder="Enter how the issue was resolved..."
                    )

                    update_button = st.form_submit_button(
                        "Save Changes",
                        use_container_width=True
                    )

                    if update_button:

                        try:
                            status_updated = update_ticket_status(
                                ticket["Database ID"],
                                new_status
                            )

                            resolution_updated = update_ticket_resolution(
                                ticket["Database ID"],
                                new_resolution.strip()
                            )

                            if status_updated and resolution_updated:
                                st.success("Ticket updated successfully!")
                                st.rerun()
                            else:
                                st.error("Unable to update ticket.")

                        except Exception as error:
                            st.error(f"Update failed: {error}")

    else:
        st.info("No tickets found.")
