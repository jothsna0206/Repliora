
import streamlit as st
import re
import hashlib
import secrets

from database.customer_service import (
    register_customer,
    get_customer_by_email,
    get_all_customers
)


# ==========================================
# PASSWORD SECURITY
# ==========================================

def hash_password(password, salt=None):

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

    _, entered_hash = hash_password(password, salt)

    return secrets.compare_digest(
        entered_hash,
        stored_hash
    )


# ==========================================
# AUTHENTICATION STATE
# ==========================================

def initialize_authentication():

    if "auth_mode" not in st.session_state:
        st.session_state.auth_mode = "signin"


# ==========================================
# SIGN IN PAGE
# ==========================================

def show_signin():

    st.markdown(
        """
        <div class="auth-welcome">WELCOME BACK</div>
        <h1 class="auth-title">Sign in to REPLIORA</h1>
        <p class="auth-subtitle">
            Your intelligent support assistant is ready to help.
        </p>
        """,
        unsafe_allow_html=True
    )

    with st.form("signin_form"):

        email = st.text_input(
            "Username or Email",
            placeholder="Enter your username or email"
        )

        password = st.text_input(
            "Password",
            placeholder="Enter your password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Sign In →",
            width="stretch"
        )

        if submitted:

            identifier = email.strip().lower()

            if not identifier or not password:

                st.error(
                    "Please enter your username/email and password."
                )

            else:

                customer = get_customer_by_email(identifier)

                # Username login support
                if customer is None:

                    customers = get_all_customers()

                    customer = next(
                        (
                            user for user in customers
                            if user["name"].lower() == identifier
                        ),
                        None
                    )

                    if customer:
                        customer = get_customer_by_email(
                            customer["email"]
                        )

                if customer is None:

                    st.error(
                        "Account not found. Please create an account."
                    )

                elif (
                    not customer.get("password_salt")
                    or not customer.get("password_hash")
                ):

                    st.error(
                        "Password credentials are missing. "
                        "Please create a new account."
                    )

                elif not verify_password(
                    password,
                    customer["password_salt"],
                    customer["password_hash"]
                ):

                    st.error("Incorrect password. Please try again.")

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
        '<div class="auth-terms">'
        'By continuing, you agree to our '
        '<a href="#">Terms of Service</a> and '
        '<a href="#">Privacy Policy</a>.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="auth-switch-text">'
        "Don't have an account yet?"
        "</div>",
        unsafe_allow_html=True
    )

    if st.button(
        "Create a REPLIORA Account",
        key="go_to_signup",
        width="stretch",
        type="secondary"
    ):

        st.session_state.auth_mode = "signup"
        st.rerun()

    if st.button(
        "Forgot Password?",
        key="forgot_password",
        width="stretch",
        type="tertiary"
    ):

        st.info(
            "Password recovery is not available yet. "
            "Please contact your support administrator."
        )


# ==========================================
# SIGN UP PAGE
# ==========================================

def show_signup():

    st.markdown(
        """
        <div class="auth-welcome">GET STARTED</div>
        <h1 class="auth-title">Create your account</h1>
        <p class="auth-subtitle">
            Join REPLIORA for smarter, personalized customer support.
        </p>
        """,
        unsafe_allow_html=True
    )

    with st.form("signup_form"):

        name = st.text_input(
            "Username",
            placeholder="Choose a username"
        )

        email = st.text_input(
            "Email Address",
            placeholder="Enter your email address"
        )

        password = st.text_input(
            "Password",
            placeholder="Create a password",
            type="password"
        )

        st.markdown(
            '<div class="password-hint">'
            'Use at least 8 characters, including letters and numbers.'
            '</div>',
            unsafe_allow_html=True
        )

        confirm_password = st.text_input(
            "Confirm Password",
            placeholder="Re-enter your password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Create Account →",
            width="stretch"
        )

        if submitted:

            name = name.strip()
            email = email.strip().lower()

            if not all([
                name,
                email,
                password,
                confirm_password
            ]):

                st.error("Please complete all fields.")

            elif len(name) < 3:

                st.error(
                    "Username must contain at least 3 characters."
                )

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
                    "Password must contain at least 8 characters, "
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

                    st.success(
                        "Your account has been created successfully!"
                    )

                    st.session_state.auth_mode = "signin"
                    st.rerun()

                except ValueError as error:

                    st.error(str(error))

                except Exception:

                    st.exception(
                        Exception(
                            "Unable to create your account. "
                            "Please try again."
                        )
                    )

    st.markdown(
        '<div class="auth-terms">'
        'By continuing, you agree to our '
        '<a href="#">Terms of Service</a> and '
        '<a href="#">Privacy Policy</a>.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="auth-switch-text">'
        'Already have an account?'
        '</div>',
        unsafe_allow_html=True
    )

    if st.button(
        "Back to Sign In",
        key="go_to_signin",
        width="stretch",
        type="secondary"
    ):

        st.session_state.auth_mode = "signin"
        st.rerun()


# ==========================================
# LOGIN PAGE LAYOUT
# ==========================================

def show_login():

    initialize_authentication()

    st.markdown(
        """
        <div class="auth-brand">
            <div class="auth-brand-icon">✦</div>
            <div>
                <div class="auth-brand-name">REPLIORA</div>
                <div class="auth-brand-tagline">
                    WE DON'T JUST ANSWER. WE REMEMBER.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        with st.container(key="auth-card"):

            if st.session_state.auth_mode == "signin":

                show_signin()

            else:

                show_signup()

    st.markdown(
        """
        <div class="auth-bottom">
            Intelligent Customer Support · Powered by AI Memory
        </div>
        """,
        unsafe_allow_html=True
    )
