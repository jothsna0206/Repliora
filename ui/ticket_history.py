
import streamlit as st
import pandas as pd

from database.ticket_service import (
    get_customer_history,
    update_ticket_status,
    update_ticket_resolution
)


def show_ticket_history():

    st.title("Ticket History")
    st.caption("View your support requests and track their progress.")

    customer = st.session_state.get("user", {})
    customer_id = customer.get("customer_id")

    if not customer_id:
        st.warning("Please sign in to view your tickets.")
        return

    try:
        db_tickets = get_customer_history(customer_id)
    except Exception:
        st.error("Unable to load your ticket history.")
        return

    tickets = []

    for ticket in db_tickets:
        tickets.append({
            "id": ticket["ticket_id"],
            "Ticket ID": f"TK{ticket['ticket_id']}",
            "Issue": ticket["issue"],
            "Category": ticket["category"],
            "Priority": ticket.get("priority") or "Medium",
            "Description": ticket.get("description") or "",
            "Status": ticket.get("status") or "Open",
            "AI Response": ticket.get("ai_response") or "No response available yet.",
            "Resolution": ticket.get("resolution") or "",
            "Created At": ticket.get("created_at", "")
        })

    total = len(tickets)
    open_count = sum(t["Status"] == "Open" for t in tickets)
    pending_count = sum(t["Status"] == "Pending" for t in tickets)
    resolved_count = sum(t["Status"] == "Resolved" for t in tickets)

    st.markdown("### Ticket Summary")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total", total)
    col2.metric("Open", open_count)
    col3.metric("Pending", pending_count)
    col4.metric("Resolved", resolved_count)

    st.divider()
    st.markdown("### Your Support Requests")

    col1, col2 = st.columns([2, 1])

    with col1:
        search = st.text_input(
            "Search tickets",
            placeholder="Search ticket ID or issue..."
        )

    with col2:
        status_filter = st.selectbox(
            "Filter status",
            ["All", "Open", "Pending", "Resolved"]
        )

    filtered = tickets

    if search:
        filtered = [
            ticket for ticket in filtered
            if search.lower() in ticket["Ticket ID"].lower()
            or search.lower() in ticket["Issue"].lower()
        ]

    if status_filter != "All":
        filtered = [
            ticket for ticket in filtered
            if ticket["Status"] == status_filter
        ]

    if not filtered:
        st.info("No tickets match your search.")
        return

    df = pd.DataFrame([
        {
            "Ticket ID": t["Ticket ID"],
            "Issue": t["Issue"],
            "Category": t["Category"],
            "Priority": t["Priority"],
            "Status": t["Status"]
        }
        for t in filtered
    ])

    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("### Ticket Details")

    for ticket in filtered:

        with st.expander(
            f"{ticket['Ticket ID']} · {ticket['Issue']}"
        ):

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Category:**", ticket["Category"])
                st.write("**Priority:**", ticket["Priority"])

            with col2:
                st.write("**Status:**", ticket["Status"])
                st.write("**Created:**", ticket["Created At"])

            st.markdown("**Description**")
            st.write(ticket["Description"])

            st.markdown("**AI Support Response**")
            st.info(ticket["AI Response"])

            with st.form(f"update_ticket_{ticket['id']}"):

                st.markdown("**Update ticket**")

                status_options = ["Open", "Pending", "Resolved"]
                current_status = (
                    ticket["Status"]
                    if ticket["Status"] in status_options
                    else "Open"
                )

                new_status = st.selectbox(
                    "Ticket Status",
                    status_options,
                    index=status_options.index(current_status)
                )

                new_resolution = st.text_area(
                    "Resolution Details",
                    value=ticket["Resolution"],
                    placeholder="Enter resolution details..."
                )

                save = st.form_submit_button(
                    "Save Changes",
                    type="primary",
                    use_container_width=True
                )

                if save:
                    try:
                        status_updated = update_ticket_status(
                            ticket["id"],
                            new_status
                        )

                        resolution_updated = update_ticket_resolution(
                            ticket["id"],
                            new_resolution.strip()
                        )

                        if status_updated and resolution_updated:
                            st.success("Ticket updated successfully.")
                            st.rerun()
                        else:
                            st.error("Unable to update this ticket.")

                    except Exception:
                        st.error("An error occurred while updating the ticket.")
