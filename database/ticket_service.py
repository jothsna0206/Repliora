
from database.db import get_connection


# 1. Create a new support ticket
def create_ticket(customer_id, issue, category, description=""):

    if not issue.strip() or not category.strip():
        raise ValueError("Issue and category are required")

    with get_connection() as conn:

        cursor = conn.execute("""
            INSERT INTO tickets (
                customer_id,
                issue,
                category,
                description
            )
            VALUES (?, ?, ?, ?)
        """, (
            customer_id,
            issue.strip(),
            category.strip(),
            description.strip()
        ))

        return cursor.lastrowid


# 2. Get ticket details using ticket ID
def get_ticket(ticket_id):

    with get_connection() as conn:

        ticket = conn.execute("""
            SELECT *
            FROM tickets
            WHERE ticket_id = ?
        """, (ticket_id,)).fetchone()

        return dict(ticket) if ticket else None


# 3. Store AI-generated response
def update_ticket_response(ticket_id, answer):

    with get_connection() as conn:

        cursor = conn.execute("""
            UPDATE tickets
            SET ai_response = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
        """, (answer, ticket_id))

        return cursor.rowcount > 0


# 4. Retrieve all tickets of a customer
def get_customer_history(customer_id):

    with get_connection() as conn:

        tickets = conn.execute("""
            SELECT *
            FROM tickets
            WHERE customer_id = ?
            ORDER BY created_at DESC, ticket_id DESC
        """, (customer_id,)).fetchall()

        return [dict(ticket) for ticket in tickets]


# 5. Update ticket status
def update_ticket_status(ticket_id, status):

    allowed_statuses = ["Open", "Pending", "Resolved"]

    if status not in allowed_statuses:
        raise ValueError("Invalid ticket status")

    with get_connection() as conn:

        cursor = conn.execute("""
            UPDATE tickets
            SET status = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
        """, (status, ticket_id))

        return cursor.rowcount > 0


# 6. Store actual issue resolution
def update_ticket_resolution(ticket_id, resolution):

    with get_connection() as conn:

        cursor = conn.execute("""
            UPDATE tickets
            SET resolution = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
        """, (resolution, ticket_id))

        return cursor.rowcount > 0


# 7. Get all support tickets
def get_all_tickets():

    with get_connection() as conn:

        tickets = conn.execute("""
            SELECT
                tickets.*,
                customers.name,
                customers.email
            FROM tickets
            JOIN customers
            ON tickets.customer_id = customers.customer_id
            ORDER BY tickets.created_at DESC
        """).fetchall()

        return [dict(ticket) for ticket in tickets]


# 8. Get tickets based on status
def get_tickets_by_status(status):

    if status not in ["Open", "Pending", "Resolved"]:
        raise ValueError("Invalid ticket status")

    with get_connection() as conn:

        tickets = conn.execute("""
            SELECT *
            FROM tickets
            WHERE status = ?
            ORDER BY created_at DESC
        """, (status,)).fetchall()

        return [dict(ticket) for ticket in tickets]


if __name__ == "__main__":

    from database.customer_service import register_customer

    # Register a sample customer
    customer_id = register_customer(
        "Rahul Sharma",
        "rahul@gmail.com"
    )

    # Create a support ticket
    ticket_id = create_ticket(
        customer_id,
        "Unable to login",
        "Account",
        "My password is not working"
    )

    print("Ticket created successfully!")
    print("Ticket ID:", ticket_id)

    # Store sample AI response
    update_ticket_response(
        ticket_id,
        "Please try resetting your password."
    )

    # Store resolution
    update_ticket_resolution(
        ticket_id,
        "Password reset successfully."
    )

    # Update status
    update_ticket_status(ticket_id, "Resolved")

    # Display ticket details
    print("\nTicket Details:")
    print(get_ticket(ticket_id))

    # Display customer history
    print("\nCustomer History:")
    print(get_customer_history(customer_id))

    # Display all tickets
    print("\nAll Tickets:")
    print(get_all_tickets())

    print("\nTicket management testing completed!")
