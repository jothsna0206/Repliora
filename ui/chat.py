
import streamlit as st


def show_chat():

    st.title("💬 AI Support Assistant")
    st.caption("Get instant help from your intelligent support agent.")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! 👋 Welcome to RecallDesk AI. How can I help you today?"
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

        # Temporary response until Member 4 integrates Groq
        answer = (
            "Thank you for explaining your issue! 😊 "
            "Your request has been received. "
            "Our AI support system will analyze your issue "
            "and provide a personalized solution."
        )

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        with st.chat_message("assistant"):
            st.markdown(answer)
