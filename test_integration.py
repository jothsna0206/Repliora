
from support_service import handle_customer_issue

try:
    response = handle_customer_issue(
        customer_id="101",
        customer_name="Rahul",
        issue="I cannot log in to my account again.",
        ticket_id="TICKET-002"
    )

    print("\n========== REPLIORA RESPONSE ==========")
    print(response)
    print("=======================================")

finally:
    from memory.hindsight_client import get_hindsight_client
    get_hindsight_client().close()
