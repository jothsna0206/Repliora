
import streamlit as st


def show_chat():

    st.title("💬 AI Support Assistant")
    st.caption("Get instant help from your support assistant.")

    customer = st.session_state.get("user", {})
    customer_name = customer.get("name", "Customer")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    f"Hello {customer_name}! 👋 "
                    "Welcome to Repliora. "
                    "Please describe your issue. "
                    "Our AI integration will be available soon."
                )
            }
        ]

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Customer input
    prompt = st.chat_input("Describe your issue here...")

    if prompt:

        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        # Temporary response until Person 4 integration
        answer = (
            "Thank you for explaining your issue! "
            "Your message has been received. "
            "Our AI support integration will be connected soon."
        )

        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )
