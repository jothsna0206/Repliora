import traceback
from ai.response_generator import generate_response
from memory.memory_service import (
    get_memories,
    save_memory,
    create_customer_bank
)


def handle_customer_issue(customer_id, customer_name, issue, ticket_id=None):

    customer_id = str(customer_id)

    try:
        print("Retrieving customer history...")

        try:
            memories = get_memories(customer_id, issue)

        except Exception as error:
            # Create the customer's Hindsight bank if it does not exist.
            if "Bank" in str(error) and "not found" in str(error):
                print(f"Creating memory bank for customer-{customer_id}...")

                create_customer_bank(customer_id, customer_name)

                # Retry memory retrieval after creating the bank.
                memories = get_memories(customer_id, issue)
            else:
                raise

        memory_text = []

        for item in memories:
            if isinstance(item, dict):
                memory_text.append(item.get("text", ""))
            else:
                memory_text.append(str(item))

        print("Memories retrieved:", len(memory_text))
        print("Generating personalized response...")

        answer = generate_response(
            issue=issue,
            memories=memory_text,
            customer_name=customer_name
        )

        conversation = f"""
Customer: {customer_name}
Issue: {issue}
Support Response: {answer}
"""

        print("Saving new interaction...")

        save_memory(
            customer_id,
            conversation,
            ticket_id=ticket_id
        )

        return answer

    except Exception as error:
        print("\n========== REPLIORA ERROR ==========")
        print("Error:", repr(error))
        traceback.print_exc()
        print("====================================\n")

    return "Sorry, our support service is temporarily unavailable. Please try again."
