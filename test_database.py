
from database.models import create_tables

from database.customer_service import (
    register_customer,
    get_customer,
    get_customer_by_email,
    get_all_customers
)

from database.ticket_service import (
    create_ticket,
    get_ticket,
    update_ticket_response,
    get_customer_history,
    update_ticket_status,
    update_ticket_resolution,
    get_all_tickets,
    get_tickets_by_status
)


print("\n========== REPLIORA DATABASE TEST ==========\n")


# STEP 1: Create database tables
create_tables()


# STEP 2: Register customer
customer_id = register_customer(
    "Rahul Sharma",
    "rahul@gmail.com"
)

print("\nCustomer registered!")
print("Customer ID:", customer_id)


# STEP 3: Retrieve customer
customer = get_customer(customer_id)

print("\nCustomer Details:")
print(customer)


# STEP 4: Search customer by email
print("\nSearch Customer by Email:")
print(get_customer_by_email("rahul@gmail.com"))


# STEP 5: Create support ticket
ticket_id = create_ticket(
    customer_id,
    "Unable to login",
    "Account",
    "I am entering the correct password but login is failing."
)

print("\nTicket Created!")
print("Ticket ID:", ticket_id)


# STEP 6: Store AI response
update_ticket_response(
    ticket_id,
    "Please try resetting your password."
)

print("\nAI response saved!")


# STEP 7: Store actual resolution
update_ticket_resolution(
    ticket_id,
    "Password reset was successful."
)

print("Resolution saved!")


# STEP 8: Update ticket status
update_ticket_status(ticket_id, "Resolved")

print("Ticket status updated!")


# STEP 9: Retrieve ticket
print("\nTicket Details:")
print(get_ticket(ticket_id))


# STEP 10: Retrieve customer history
print("\nCustomer Ticket History:")

history = get_customer_history(customer_id)

for ticket in history:
    print(ticket)


# STEP 11: Retrieve all customers
print("\nAll Customers:")
print(get_all_customers())


# STEP 12: Retrieve all tickets
print("\nAll Tickets:")
print(get_all_tickets())


# STEP 13: Filter resolved tickets
print("\nResolved Tickets:")
print(get_tickets_by_status("Resolved"))


print("\n========== ALL TESTS COMPLETED ==========")
