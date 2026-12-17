
from memory.memory_service import (
    create_customer_bank,
    save_memory,
    get_memories,
    reflect_on_customer
)

CUSTOMER_ID = "101"
CUSTOMER_NAME = "Rahul"

try:
    # STEP 1: Create customer memory bank
    print("\n1. Creating customer memory bank...")

    bank_id = create_customer_bank(
        CUSTOMER_ID,
        CUSTOMER_NAME
    )

    print("Bank created:", bank_id)

    # STEP 2: Save customer conversation
    print("\n2. Saving customer conversation...")

    conversation = """
    Customer: Rahul reported that he cannot log in.
    Support: We suggested a password reset.
    Customer: Password reset worked temporarily,
    but the login problem returned the next day.
    Outcome: Issue is not permanently resolved.
    """

    result = save_memory(
        CUSTOMER_ID,
        conversation,
        ticket_id="TICKET-001"
    )

    print("Memory saved successfully!")
    print("Result:", result)

    # STEP 3: Recall previous customer history
    print("\n3. Retrieving customer memories...")

    memories = get_memories(
        CUSTOMER_ID,
        "What happened during Rahul's previous login issue?"
    )

    print("Retrieved memories:")

    for memory in memories:
        print(memory)

    # STEP 4: Reflect on customer history
    print("\n4. Generating customer insights...")

    insight = reflect_on_customer(
        CUSTOMER_ID,
        "What should support know before helping Rahul with another login issue?"
    )

    print("Customer insight:")
    print(insight)

except Exception as error:
    print("\nHindsight test failed:")
    print(type(error).__name__, error)

finally:
    from memory.hindsight_client import get_hindsight_client
    get_hindsight_client().close()
