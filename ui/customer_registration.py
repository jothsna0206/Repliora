
import streamlit as st
import re


def show_registration():

    st.title("👤 Customer Registration")
    st.caption("Create your customer profile to access personalized support.")

    # Check existing customer
    if "customer" not in st.session_state:
        st.session_state.customer = None

    if st.session_state.customer:
        customer = st.session_state.customer

        st.success("You are already registered!")

        st.markdown("### Your Profile")

        st.write("**Customer ID:**", customer["customer_id"])
        st.write("**Name:**", customer["name"])
        st.write("**Email:**", customer["email"])

        if st.button("Register Another Customer"):
            st.session_state.customer = None
            st.rerun()

        return

    with st.form("registration_form"):

        st.subheader("Personal Information")

        name = st.text_input(
            "Full Name",
            placeholder="Enter your full name"
        )

        email = st.text_input(
            "Email Address",
            placeholder="example@gmail.com"
        )

        submitted = st.form_submit_button(
            "Create Account 🚀",
            use_container_width=True
        )

        if submitted:

            if not name.strip() or not email.strip():
                st.error("Please fill in all fields.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email.strip()
            ):
                st.error("Please enter a valid email address.")

            else:
                customer_id = f"CUST{1001}"

                st.session_state.customer = {
                    "customer_id": customer_id,
                    "name": name.strip(),
                    "email": email.strip()
                }

                st.success("Registration successful!")
                st.info(f"Your Customer ID is {customer_id}")

                st.rerun()
