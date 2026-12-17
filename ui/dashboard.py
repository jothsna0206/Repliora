
import streamlit as st
def show_dashboard():

    st.markdown(
        '<div class="main-title">Welcome to  Repliora👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your intelligent customer support overview.</div>',
        unsafe_allow_html=True
    )

    # Dashboard statistics
    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("Total Customers", "248", "↑ 12% this month"),
        ("Total Tickets", "536", "↑ 8% this month"),
        ("Open Tickets", "42", "Needs attention"),
        ("Resolved Tickets", "494", "92% resolution rate")
    ]

    for column, metric in zip(
        [col1, col2, col3, col4], metrics
    ):
        with column:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{metric[0]}</div>
                    <div class="metric-value">{metric[1]}</div>
                    <div class="metric-note">{metric[2]}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown(
        '<div class="section-heading">Recent Support Activity</div>',
        unsafe_allow_html=True
    )

    # Sample data for frontend preview
    tickets = [
        ["#TK101", "Login issue", "Technical", "Open"],
        ["#TK102", "Payment failed", "Billing", "Resolved"],
        ["#TK103", "OTP not received", "Account", "Pending"],
        ["#TK104", "Unable to update profile", "Account", "Resolved"],
        ["#TK105", "Application error", "Technical", "Open"]
    ]

    st.dataframe(
        {
            "Ticket ID": [t[0] for t in tickets],
            "Issue": [t[1] for t in tickets],
            "Category": [t[2] for t in tickets],
            "Status": [t[3] for t in tickets]
        },
        use_container_width=True,
        hide_index=True
    )

    st.markdown(
        '<div class="section-heading">Quick Overview</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:
        st.info("💬 AI Support: Customers can submit issues and receive AI-generated solutions.")

    with right:
        st.success("🧠 Hindsight Memory: Returning customers can receive personalized support using previous interactions.")
