
from database.db import get_connection


# 1. Register a new customer
def register_customer(name, email):

    name = name.strip()
    email = email.strip().lower()

    if not name or not email:
        raise ValueError("Name and email are required")

    with get_connection() as conn:

        # Check whether customer already exists
        existing_customer = conn.execute(
            "SELECT customer_id FROM customers WHERE email = ?",
            (email,)
        ).fetchone()

        if existing_customer:
            return existing_customer["customer_id"]

        # Insert new customer
        cursor = conn.execute("""
            INSERT INTO customers (name, email)
            VALUES (?, ?)
        """, (name, email))

        return cursor.lastrowid


# 2. Get customer using customer ID
def get_customer(customer_id):

    with get_connection() as conn:

        customer = conn.execute("""
            SELECT *
            FROM customers
            WHERE customer_id = ?
        """, (customer_id,)).fetchone()

        if customer:
            return dict(customer)

        return None


# 3. Get customer using email
def get_customer_by_email(email):

    with get_connection() as conn:

        customer = conn.execute("""
            SELECT *
            FROM customers
            WHERE email = ?
        """, (email.strip().lower(),)).fetchone()

        if customer:
            return dict(customer)

        return None


# 4. Get all registered customers
def get_all_customers():

    with get_connection() as conn:

        customers = conn.execute("""
            SELECT *
            FROM customers
            ORDER BY customer_id DESC
        """).fetchall()

        return [dict(customer) for customer in customers]


if __name__ == "__main__":

    customer_id = register_customer(
        "Rahul Sharma",
        "rahul@gmail.com"
    )

    print("Customer registered successfully!")
    print("Customer ID:", customer_id)

    print("Customer Details:")
    print(get_customer(customer_id))

    print("All Customers:")
    print(get_all_customers())
