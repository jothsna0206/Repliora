
import sqlite3

# Connect to database
connection = sqlite3.connect("database/repliora.db")

# Display customers
print("\n========== CUSTOMER DETAILS ==========")

customers = connection.execute("""
    SELECT * FROM customers
""").fetchall()

for customer in customers:
    print(customer)


# Display tickets
print("\n========== TICKET DETAILS ==========")

tickets = connection.execute("""
    SELECT * FROM tickets
""").fetchall()

for ticket in tickets:
    print(ticket)


# Display customer and ticket relationship
print("\n========== CUSTOMER TICKET HISTORY ==========")

records = connection.execute("""
    SELECT
        customers.name,
        customers.email,
        tickets.ticket_id,
        tickets.issue,
        tickets.category,
        tickets.ai_response,
        tickets.status
    FROM customers
    JOIN tickets
    ON customers.customer_id = tickets.customer_id
""").fetchall()

for record in records:
    print(record)

connection.close()

print("\nDATABASE VERIFICATION COMPLETED!")
