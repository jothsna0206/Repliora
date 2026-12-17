
from ai.response_generator import generate_response

from memory.memory_service import (
    get_memories,
    save_memory
)


def handle_customer_issue(
    customer_id,
    customer_name,
    issue,
    ticket_id=None
):
    try:
        # STEP 1: Retrieve previous customer memories
        print("Retrieving customer history...")

        memories = get_memories(
            customer_id,
            issue
        )

        # STEP 2: Convert recalled memory objects into text
        memory_text = []

        for item in memories:
            if isinstance(item, dict):
                memory_text.append(item.get("text", ""))
            else:
                memory_text.append(str(item))

        print("Memories retrieved:", len(memory_text))

        # STEP 3: Generate an AI response using memories
        print("Generating personalized response...")

        answer = generate_response(
            issue=issue,
            memories=memory_text,
            customer_name=customer_name
        )

        # STEP 4: Save the new interaction
        conversation = f"""
        Customer: {customer_name}
        Issue: {issue}

        Support Response:
        {answer}
        """

        print("Saving new interaction...")

        save_memory(
            customer_id,
            conversation,
            ticket_id=ticket_id
        )

        # STEP 5: Return the response
        return answer

    except Exception as error:
        print("Support service error:", error)

        return (
            "Sorry, our support service is temporarily "
            "unavailable. Please try again."
        )
