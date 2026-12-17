
import streamlit as st
import inspect

import database.ticket_service as ticket_service


def show_ticket_form():

    st.title("🎫 Submit a Support Ticket")
    st.caption("Tell us about your problem. Our support team will help you.")

    customer = st.session_state.get("user", {})
    customer_id = customer.get("customer_id")

    if not customer_id:
        st.error("Please sign in before submitting a ticket.")
        return

    with st.form("ticket_form"):

        st.subheader("Ticket Information")

        name = customer.get("name", "")
        email = customer.get("email", "")

        st.text_input(
            "Customer Name",
            value=name,
            disabled=True
        )

        st.text_input(
            "Email Address",
            value=email,
            disabled=True
        )

        issue = st.text_input(
            "Issue Title",
            placeholder="Example: Unable to login"
        )

        category = st.selectbox(
            "Issue Category",
            ["Technical", "Account", "Billing", "Payment", "Other"]
        )

        priority = st.selectbox(
            "Priority",
            ["Low", "Medium", "High", "Urgent"]
        )

        description = st.text_area(
            "Describe Your Issue",
            placeholder="Explain your problem in detail...",
            height=150
        )

        submitted = st.form_submit_button(
            "Submit Ticket 🚀",
            use_container_width=True
        )

    if submitted:

        if not issue.strip() or not description.strip():
            st.error("Please fill in all the required fields.")

        else:
            try:
                # Temporary debugging information
                function = ticket_service.create_ticket

                st.write(
                    "DEBUG - Function signature:",
                    inspect.signature(function)
                )

                st.write(
                    "DEBUG - Function location:",
                    inspect.getfile(function)
                )

                ticket_id = function(
                    customer_id,
                    issue,
                    category,
                    description,
                    priority
                )

                st.success(
                    f"Ticket submitted successfully! "
                    f"Your Ticket ID is TK{ticket_id}"
                )

                st.info(
                    "Our support team will review your ticket shortly."
                )

            except ValueError as error:
                st.error(str(error))

            except Exception as error:
                st.error(f"Unable to submit ticket: {error}")
