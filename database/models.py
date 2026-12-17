
from database.db import get_connection


def create_tables():
    with get_connection() as conn:

        # Create customers table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_salt TEXT,
                password_hash TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create tickets table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                issue TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'Medium',
                description TEXT,
                ai_response TEXT,
                status TEXT DEFAULT 'Open',
                resolution TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id)
                    REFERENCES customers(customer_id)
            )
        """)

        print("Customers table ready!")
        print("Tickets table ready!")


def migrate_customer_table():
    with get_connection() as conn:

        columns = conn.execute(
            "PRAGMA table_info(customers)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        if "password_salt" not in column_names:
            conn.execute("""
                ALTER TABLE customers
                ADD COLUMN password_salt TEXT
            """)

        if "password_hash" not in column_names:
            conn.execute("""
                ALTER TABLE customers
                ADD COLUMN password_hash TEXT
            """)

        print("Password columns checked successfully!")


def migrate_ticket_table():
    with get_connection() as conn:

        columns = conn.execute(
            "PRAGMA table_info(tickets)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        if "priority" not in column_names:
            conn.execute("""
                ALTER TABLE tickets
                ADD COLUMN priority TEXT NOT NULL DEFAULT 'Medium'
            """)
            print("Priority column added successfully!")
        else:
            print("Priority column already exists!")

        if "ai_response" not in column_names:
            conn.execute("""
                ALTER TABLE tickets
                ADD COLUMN ai_response TEXT
            """)

        if "status" not in column_names:
            conn.execute("""
                ALTER TABLE tickets
                ADD COLUMN status TEXT DEFAULT 'Open'
            """)

        if "resolution" not in column_names:
            conn.execute("""
                ALTER TABLE tickets
                ADD COLUMN resolution TEXT
            """)

        if "updated_at" not in column_names:
            conn.execute("""
                ALTER TABLE tickets
                ADD COLUMN updated_at TIMESTAMP
            """)

        print("Ticket migration completed!")


def initialize_database():
    create_tables()
    migrate_customer_table()
    migrate_ticket_table()

    print("Database initialized successfully!")


if __name__ == "__main__":
    initialize_database()
