
from database.db import get_connection


# Function to create database tables
def create_tables():

    # Connect to SQLite database
    with get_connection() as conn:

        # 1. Create Customers Table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 2. Create Tickets Table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                issue TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                ai_response TEXT,

                status TEXT NOT NULL DEFAULT 'Open'
                CHECK(status IN ('Open', 'Pending', 'Resolved')),

                resolution TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY(customer_id)
                REFERENCES customers(customer_id)
            )
        """)

    print("Customers table created successfully!")
    print("Tickets table created successfully!")


# Execute function when this file runs directly
if __name__ == "__main__":
    create_tables()
