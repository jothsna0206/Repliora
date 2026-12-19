
import streamlit as st
import logging

from database.ticket_service import create_ticket

logger = logging.getLogger(__name__)


def show_ticket_form():

    st.title("Submit a Support Ticket")
    st.caption("Tell us what happened. We're here to help.")

    customer = st.session_state.get("user", {})
    customer_id = customer.get("customer_id")

    if not customer_id:
        st.warning("Please sign in before submitting a ticket.")
        return

    st.markdown("### Ticket Information")

    with st.container(border=True):

        st.markdown("#### Your account")

        col1, col2 = st.columns(2)

        with col1:
            st.text_input(
                "Customer Name",
                value=customer.get("name", ""),
                disabled=True,
                key="ticket_customer_name"
            )

        with col2:
            st.text_input(
                "Email Address",
                value=customer.get("email", ""),
                disabled=True,
                key="ticket_customer_email"
            )

        st.divider()

        with st.form("ticket_form", clear_on_submit=True):

            issue = st.text_input(
                "Issue Title *",
                placeholder="Example: Unable to log in"
            )

            col1, col2 = st.columns(2)

            with col1:
                category = st.selectbox(
                    "Issue Category",
                    ["Technical", "Account", "Billing", "Payment", "Other"]
                )

            with col2:
                priority = st.selectbox(
                    "Priority",
                    ["Low", "Medium", "High", "Urgent"],
                    index=1
                )

            description = st.text_area(
                "Describe Your Issue *",
                placeholder="Please explain what happened and any steps you have already tried.",
                height=150
            )

            submitted = st.form_submit_button(
                "Submit Ticket",
                type="primary",
                use_container_width=True
            )

    if submitted:

        if not issue.strip() or not description.strip():
            st.error("Please complete the issue title and description.")

        else:
            try:
                ticket_id = create_ticket(
                    customer_id,
                    issue.strip(),
                    category,
                    description.strip(),
                    priority
                )

                st.session_state["last_submitted_ticket"] = ticket_id

                st.success("Your support ticket was submitted successfully!")

                st.markdown(
                    f"""
                    <div style="
                        background:#f0ebfa;
                        border:1px solid #ded3f4;
                        border-radius:12px;
                        padding:20px;
                        margin-top:12px;
                    ">
                        <div style="color:#62527f;font-size:13px;">
                            YOUR TICKET REFERENCE
                        </div>
                        <div style="
                            color:#6842c2;
                            font-size:28px;
                            font-weight:800;
                            margin:8px 0;
                        ">
                            TK{ticket_id}
                        </div>
                        <div style="color:#514d5e;">
                            Your request has been recorded.
                            You can track its progress in Ticket History.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            except ValueError as error:
                st.error(str(error))

            except Exception:
                logger.exception("Ticket submission failed")
                st.error(
                    "We couldn't submit your ticket right now. "
                    "Please try again."
                )
