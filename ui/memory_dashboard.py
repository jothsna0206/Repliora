
import streamlit as st


def show_memory_dashboard():

    st.title("🧠 Hindsight Memory Dashboard")

    st.caption(
        "Explore what RecallDesk AI remembers about customer interactions."
    )

    # Summary cards
    col1, col2, col3 = st.columns(3)

    col1.metric("Stored Memories", "128")
    col2.metric("Retrieved Memories", "36")
    col3.metric("Returning Customers", "24")

    st.markdown("---")

    st.subheader("🔍 Search Customer Memories")

    customer_id = st.text_input(
        "Customer ID",
        placeholder="Enter customer ID..."
    )

    if st.button("Retrieve Memories", use_container_width=True):

        if customer_id.strip():

            st.session_state["searched_customer"] = customer_id

            st.success(
                f"Memory search requested for {customer_id}"
            )

        else:
            st.warning("Please enter a Customer ID.")

    # Sample memory display
    st.markdown("### 📚 Previous Customer Interactions")

    memories = [
        {
            "customer": "CUST001",
            "issue": "Login problem",
            "solution": "Password reset",
            "outcome": "Successfully resolved",
            "date": "December 10, 2026"
        },
        {
            "customer": "CUST001",
            "issue": "OTP not received",
            "solution": "Check registered mobile number",
            "outcome": "Pending confirmation",
            "date": "December 12, 2026"
        },
        {
            "customer": "CUST002",
            "issue": "Payment failure",
            "solution": "Verify transaction status",
            "outcome": "Successfully resolved",
            "date": "December 14, 2026"
        }
    ]

    selected_customer = st.session_state.get(
        "searched_customer", "CUST001"
    )

    customer_memories = [
        m for m in memories
        if m["customer"].lower() == selected_customer.lower()
    ]

    if customer_memories:

        for memory in customer_memories:

            with st.container(border=True):

                st.markdown(f"**Issue:** {memory['issue']}")

                st.write("**Previous Solution:**", memory["solution"])

                st.write("**Outcome:**", memory["outcome"])

                st.caption(
                    f"Customer: {memory['customer']} | {memory['date']}"
                )

    else:
        st.info("No sample memories found for this customer.")

    st.markdown("---")

    st.subheader("⚙️ How Hindsight Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📥 RETAIN")
        st.write("Store previous customer interactions.")

    with col2:
        st.markdown("### 🔎 RECALL")
        st.write("Retrieve relevant previous memories.")

    with col3:
        st.markdown("### 💡 REFLECT")
        st.write("Generate insights from stored experiences.")
