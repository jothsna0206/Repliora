
from database.db import get_connection


# 1. Register a new customer with password credentials
def register_customer(name, email, password_salt, password_hash):

    name = name.strip()
    email = email.strip().lower()

    if not name or not email:
        raise ValueError("Name and email are required")

    if not password_salt or not password_hash:
        raise ValueError("Password credentials are required")

    with get_connection() as conn:

        existing_customer = conn.execute(
            "SELECT customer_id FROM customers WHERE email = ?",
            (email,)
        ).fetchone()

        if existing_customer:
            raise ValueError("This email is already registered")

        cursor = conn.execute("""
            INSERT INTO customers (
                name, email, password_salt, password_hash
            )
            VALUES (?, ?, ?, ?)
        """, (name, email, password_salt, password_hash))

        return cursor.lastrowid


# 2. Get customer using customer ID
def get_customer(customer_id):

    with get_connection() as conn:

        customer = conn.execute("""
            SELECT *
            FROM customers
            WHERE customer_id = ?
        """, (customer_id,)).fetchone()

        return dict(customer) if customer else None


# 3. Get customer using email
def get_customer_by_email(email):

    with get_connection() as conn:

        customer = conn.execute("""
            SELECT *
            FROM customers
            WHERE email = ?
        """, (email.strip().lower(),)).fetchone()

        return dict(customer) if customer else None


# 4. Get all registered customers
def get_all_customers():

    with get_connection() as conn:

        customers = conn.execute("""
            SELECT customer_id, name, email, created_at
            FROM customers
            ORDER BY customer_id DESC
        """).fetchall()

        return [dict(customer) for customer in customers]
