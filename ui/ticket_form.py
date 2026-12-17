
import streamlit as st


def show_ticket_form():

    st.title("🎫 Submit a Support Ticket")
    st.caption("Tell us about your problem. Our support team will help you.")

    with st.form("ticket_form"):

        st.subheader("Ticket Information")

        name = st.text_input("Customer Name", placeholder="Enter your name")

        email = st.text_input("Email Address", placeholder="Enter your email")

        issue = st.text_input(
            "Issue Title",
            placeholder="Example: Unable to login"
        )

        category = st.selectbox(
            "Issue Category",
            [
                "Technical",
                "Account",
                "Billing",
                "Payment",
                "Other"
            ]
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

            if not name or not email or not issue or not description:
                st.error("Please fill in all the required fields.")

            elif "@" not in email or "." not in email:
                st.error("Please enter a valid email address.")

            else:
                if "tickets" not in st.session_state:
                    st.session_state.tickets = []

                ticket_id = f"TK{1001 + len(st.session_state.tickets)}"

                st.session_state.tickets.append({
                    "Ticket ID": ticket_id,
                    "Customer": name,
                    "Email": email,
                    "Issue": issue,
                    "Category": category,
                    "Priority": priority,
                    "Description": description,
                    "Status": "Open"
                })

                st.success(
                    f"Ticket submitted successfully! Your Ticket ID is {ticket_id}"
                )

                st.info("Our support assistant will help you shortly.")
