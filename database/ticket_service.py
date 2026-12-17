
from database.db import get_connection


def create_ticket(customer_id, issue, category, description="", priority="Medium"):
    if not issue.strip() or not category.strip():
        raise ValueError("Issue and category are required")

    allowed_priorities = ["Low", "Medium", "High", "Urgent"]

    if priority not in allowed_priorities:
        raise ValueError("Invalid ticket priority")

    with get_connection() as conn:
        customer = conn.execute(
            "SELECT customer_id FROM customers WHERE customer_id = ?",
            (customer_id,)
        ).fetchone()

        if not customer:
            raise ValueError("Customer does not exist")

        cursor = conn.execute(
            """
            INSERT INTO tickets (
                customer_id, issue, category, priority, description
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (customer_id, issue.strip(), category.strip(),
             priority, description.strip())
        )

        return cursor.lastrowid


def get_ticket(ticket_id):
    with get_connection() as conn:
        ticket = conn.execute(
            "SELECT * FROM tickets WHERE ticket_id = ?",
            (ticket_id,)
        ).fetchone()
        return dict(ticket) if ticket else None


def update_ticket_response(ticket_id, answer):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            UPDATE tickets
            SET ai_response = ?, updated_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
            """,
            (answer, ticket_id)
        )
        return cursor.rowcount > 0


def get_customer_history(customer_id):
    with get_connection() as conn:
        tickets = conn.execute(
            """
            SELECT * FROM tickets
            WHERE customer_id = ?
            ORDER BY created_at DESC, ticket_id DESC
            """,
            (customer_id,)
        ).fetchall()
        return [dict(ticket) for ticket in tickets]


def update_ticket_status(ticket_id, status):
    if status not in ["Open", "Pending", "Resolved"]:
        raise ValueError("Invalid ticket status")

    with get_connection() as conn:
        cursor = conn.execute(
            """
            UPDATE tickets
            SET status = ?, updated_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
            """,
            (status, ticket_id)
        )
        return cursor.rowcount > 0


def update_ticket_resolution(ticket_id, resolution):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            UPDATE tickets
            SET resolution = ?, updated_at = CURRENT_TIMESTAMP
            WHERE ticket_id = ?
            """,
            (resolution, ticket_id)
        )
        return cursor.rowcount > 0


def get_all_tickets():
    with get_connection() as conn:
        tickets = conn.execute(
            """
            SELECT tickets.*, customers.name, customers.email
            FROM tickets
            JOIN customers ON tickets.customer_id = customers.customer_id
            ORDER BY tickets.created_at DESC
            """
        ).fetchall()
        return [dict(ticket) for ticket in tickets]


def get_tickets_by_status(status):
    if status not in ["Open", "Pending", "Resolved"]:
        raise ValueError("Invalid ticket status")

    with get_connection() as conn:
        tickets = conn.execute(
            """
            SELECT * FROM tickets
            WHERE status = ?
            ORDER BY created_at DESC
            """,
            (status,)
        ).fetchall()
        return [dict(ticket) for ticket in tickets]
