
import streamlit as st
import re
import hashlib
import secrets

from database.customer_service import (
    register_customer,
    get_customer_by_email,
    get_all_customers
)


def hash_password(password, salt=None):
    """Create a salted password hash."""

    if salt is None:
        salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200000
    ).hex()

    return salt, password_hash


def verify_password(password, salt, stored_hash):
    """Verify a password against its stored hash."""

    _, entered_hash = hash_password(password, salt)

    return secrets.compare_digest(entered_hash, stored_hash)


def initialize_authentication():

    if "auth_mode" not in st.session_state:
        st.session_state.auth_mode = "signin"


def show_signin():

    st.markdown(
        '<div class="auth-heading">Sign In</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="auth-description">'
        'Welcome back! Enter your account details to continue.'
        '</div>',
        unsafe_allow_html=True
    )

    with st.form("signin_form"):

        email = st.text_input(
            "Username or E-mail",
            placeholder="Username or E-mail"
        )

        password = st.text_input(
            "Password",
            placeholder="Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Sign In",
            use_container_width=True
        )

        if submitted:

            identifier = email.strip().lower()

            if not identifier or not password:
                st.error("Please enter your username/email and password.")

            else:

                customer = get_customer_by_email(identifier)

                # Allow login using username as well as email
                if customer is None:
                    customers = get_all_customers()

                    customer = next(
                        (
                            user for user in customers
                            if user["name"].lower() == identifier
                        ),
                        None
                    )

                    # Retrieve full customer record if found by username
                    if customer:
                        customer = get_customer_by_email(customer["email"])

                if customer is None:
                    st.error("Account not found. Please sign up first.")

                elif not customer.get("password_salt") or not customer.get("password_hash"):
                    st.error(
                        "This account has no password credentials. "
                        "Please create a new account."
                    )

                elif not verify_password(
                    password,
                    customer["password_salt"],
                    customer["password_hash"]
                ):
                    st.error("Incorrect password.")

                else:

                    st.session_state.logged_in = True

                    st.session_state.user = {
                        "name": customer["name"],
                        "email": customer["email"],
                        "customer_id": customer["customer_id"]
                    }

                    st.session_state.active_page = "Dashboard"

                    st.rerun()

    st.markdown(
        '<div class="auth-footer">'
        'By continuing, you agree to '
        '<a href="#">Terms</a> & '
        '<a href="#">Privacy Policy</a>.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    left, right = st.columns([2, 1])

    with left:
        if st.button("Forgot Password?", key="forgot_password"):
            st.info("Password recovery will be added later.")

    with right:
        if st.button("Sign Up", key="go_to_signup"):
            st.session_state.auth_mode = "signup"
            st.rerun()


def show_signup():

    st.markdown(
        '<div class="auth-heading">Create Account</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="auth-description">'
        'Create your Repliora account to get personalized support.'
        '</div>',
        unsafe_allow_html=True
    )

    with st.form("signup_form"):

        name = st.text_input(
            "Username",
            placeholder="Username"
        )

        email = st.text_input(
            "E-mail address",
            placeholder="E-mail address"
        )

        password = st.text_input(
            "Password",
            placeholder="Password",
            type="password"
        )

        st.markdown(
            '<div class="auth-helper">'
            'At least 8 characters, with letters and numbers.'
            '</div>',
            unsafe_allow_html=True
        )

        confirm_password = st.text_input(
            "Confirm Password",
            placeholder="Confirm Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Continue",
            use_container_width=True
        )

        if submitted:

            name = name.strip()
            email = email.strip().lower()

            if not all([name, email, password, confirm_password]):
                st.error("Please fill in all fields.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email
            ):
                st.error("Please enter a valid email address.")

            elif (
                len(password) < 8
                or not re.search(r"[A-Za-z]", password)
                or not re.search(r"\d", password)
            ):
                st.error(
                    "Password must have at least 8 characters, "
                    "including letters and numbers."
                )

            elif password != confirm_password:
                st.error("Passwords do not match.")

            else:

                salt, password_hash = hash_password(password)

                try:
                    register_customer(
                        name,
                        email,
                        salt,
                        password_hash
                    )

                    st.success("Account created successfully!")

                    st.session_state.auth_mode = "signin"
                    st.rerun()

                except ValueError as error:
                    st.error(str(error))

    st.markdown(
        '<div class="auth-footer">'
        'By continuing, you agree to '
        '<a href="#">Terms</a> & '
        '<a href="#">Privacy Policy</a>.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    left, right = st.columns([2, 1])

    with left:
        st.caption("Already have an account?")

    with right:
        if st.button("Sign In", key="go_to_signin"):
            st.session_state.auth_mode = "signin"
            st.rerun()


def show_login():

    initialize_authentication()

    # Center the original authentication card
    left, center, right = st.columns([1, 2, 1])

    with center:

        st.markdown("<br>", unsafe_allow_html=True)

        with st.container(key="auth-card"):

            st.markdown(
                '<div class="auth-logo">Repliora</div>',
                unsafe_allow_html=True
            )

            if st.session_state.auth_mode == "signin":
                show_signin()

            else:
                show_signup()
