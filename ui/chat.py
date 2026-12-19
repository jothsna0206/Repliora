
import streamlit as st
import logging

from support_service import handle_customer_issue

logger = logging.getLogger(__name__)


def show_chat():

    customer = st.session_state.get("user", {})
    customer_id = customer.get("customer_id")
    customer_name = customer.get("name", "Customer")

    if not customer_id:
        st.warning("Please sign in to use AI support.")
        return

    # Separate conversation history for each customer
    messages_key = f"chat_messages_{customer_id}"

    if messages_key not in st.session_state:
        st.session_state[messages_key] = [
            {
                "role": "assistant",
                "content": (
                    f"Hello {customer_name}! Welcome to REPLIORA. "
                    "How can I help you today?"
                )
            }
        ]

    messages = st.session_state[messages_key]

    # Page heading
    st.markdown(
        """
        <div class="chat-page-header">
            <div>
                <div class="chat-eyebrow">CUSTOMER SUPPORT</div>
                <h1>AI Support Assistant</h1>
                <p>
                    Get personalized assistance powered by AI
                    and your previous support interactions.
                </p>
            </div>
            <div class="chat-status">
                <span class="status-dot"></span>
                AI Assistant
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Conversation heading
    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown("### Conversation")
        st.caption("Your support history stays available during this session.")

    with col2:
        if st.button(
            "Clear chat",
            key="clear_chat",
            width="stretch"
        ):
            st.session_state[messages_key] = [
                {
                    "role": "assistant",
                    "content": (
                        f"Hello {customer_name}! Welcome back to REPLIORA. "
                        "How can I help you today?"
                    )
                }
            ]
            st.rerun()

    for message in messages:
        with st.chat_message(
                message["role"],
                avatar="👤" if message["role"] == "user" else "🤖"
        ):
                st.markdown(message["content"])
    # Chat input
    prompt = st.chat_input(
        "Describe your problem or ask a question..."
    )

    if prompt and prompt.strip():

        prompt = prompt.strip()

        # Save and display customer message
        messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        # Generate AI response
        with st.chat_message("assistant", avatar="🤖"):

            with st.spinner(
                "Remembering your history and preparing a response..."
            ):

                try:
                    answer = handle_customer_issue(
                        customer_id=str(customer_id),
                        customer_name=customer_name,
                        issue=prompt
                    )

                except Exception:
                    logger.exception(
                        "AI support request failed"
                    )

                    answer = (
                        "I'm sorry, our support service is temporarily "
                        "unavailable. Please try again."
                    )

            st.markdown(answer)

        # Save AI response
        messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()
