
import streamlit as st
import logging

from memory.memory_service import get_memories

logger = logging.getLogger(__name__)


def show_memory_dashboard():

    st.title("Hindsight Memory")
    st.caption(
        "Explore relevant memories retrieved from previous "
        "customer support interactions."
    )

    customer = st.session_state.get("user", {})
    customer_id = customer.get("customer_id")

    if not customer_id:
        st.warning("Please sign in to access customer memory.")
        return

    st.markdown("### Customer Memory Search")

    st.write(
        "Search the support history associated with your account."
    )

    with st.form("memory_search_form"):

        query = st.text_input(
            "What would you like to remember?",
            placeholder="Example: Previous login problems"
        )

        submitted = st.form_submit_button(
            "Search Memories",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not query.strip():
            st.warning("Enter a topic to search.")
        else:
            try:
                with st.spinner("Retrieving relevant memories..."):
                    memories = get_memories(
                        str(customer_id),
                        query.strip()
                    )

                st.session_state["memory_search_results"] = memories

                st.success(
                    f"Memory search completed. "
                    f"{len(memories)} relevant result(s) retrieved."
                )

            except Exception:
                logger.exception("Hindsight memory retrieval failed")
                st.error(
                    "Unable to retrieve memories. "
                    "Please check whether the Hindsight server is running."
                )

    results = st.session_state.get("memory_search_results")

    if results is not None:

        st.markdown("### Retrieved Memories")

        if results:

            for index, memory in enumerate(results, start=1):

                if isinstance(memory, dict):
                    content = (
                        memory.get("text")
                        or memory.get("content")
                        or str(memory)
                    )
                else:
                    content = str(memory)

                with st.container(border=True):
                    st.markdown(f"**Memory {index}**")
                    st.write(content)

        else:
            st.info("No relevant memories were found for this search.")

    st.divider()

    st.markdown("### How Hindsight Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("#### RETAIN")
            st.write("Save relevant customer interactions.")

    with col2:
        with st.container(border=True):
            st.markdown("#### RECALL")
            st.write("Retrieve relevant memories for a new issue.")

    with col3:
        with st.container(border=True):
            st.markdown("#### REFLECT")
            st.write("Generate insights from stored experiences.")
