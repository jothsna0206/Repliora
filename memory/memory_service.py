from memory.hindsight_client import get_hindsight_client


def create_customer_bank(customer_id, customer_name):
    client = get_hindsight_client()

    bank_id = f"customer-{customer_id}"

    bank = client.create_bank(
        bank_id=bank_id,
        name=f"{customer_name} Support Memory",
        background=(
            "Stores customer support conversations, previous issues, "
            "attempted solutions, outcomes and customer preferences."
        ),
        disposition={
            "skepticism": 3,
            "literalism": 2,
            "empathy": 4
        }
    )

    return bank.bank_id


def save_memory(customer_id, conversation, ticket_id=None):
    client = get_hindsight_client()

    bank_id = f"customer-{customer_id}"

    return client.retain(
        bank_id=bank_id,
        content=conversation,
        context="REPLIORA customer support interaction",
        metadata={
            "ticket_id": str(ticket_id) if ticket_id else "not-provided"
        }
    )


def get_memories(customer_id, issue):
    client = get_hindsight_client()

    bank_id = f"customer-{customer_id}"

    result = client.recall(
        bank_id=bank_id,
        query=issue,
        budget="mid"
    )

    return [item.model_dump() for item in result.results]


def reflect_on_customer(customer_id, question):
    client = get_hindsight_client()

    bank_id = f"customer-{customer_id}"

    result = client.reflect(
        bank_id=bank_id,
        query=question,
        budget="low",
        max_tokens=300
    )

    return result.text



# 1. Create a separate memory bank for each customer
def create_customer_bank(customer_id, customer_name):
    client = get_hindsight_client()
    bank_id = f"customer-{customer_id}"

    bank = client.create_bank(
        bank_id=bank_id,
        name=f"{customer_name} Support Memory",
        background=(
            "Stores customer support conversations, "
            "previous issues, attempted solutions, outcomes "
            "and customer preferences."
        ),
        disposition={
            "skepticism": 3,
            "literalism": 2,
            "empathy": 4
        }
    )

    return bank.bank_id


# 2. Save customer conversations into Hindsight
def save_memory(customer_id, conversation, ticket_id=None):
    client = get_hindsight_client()
    bank_id = f"customer-{customer_id}"

    result = client.retain(
        bank_id=bank_id,
        content=conversation,
        context="REPLIORA customer support interaction",
        metadata={
            "ticket_id": str(ticket_id) if ticket_id else "not-provided"
        }
    )

    return result


# 3. Retrieve relevant customer memories
def get_memories(customer_id, issue):
    client = get_hindsight_client()
    bank_id = f"customer-{customer_id}"

    result = client.recall(
        bank_id=bank_id,
        query=issue,
        budget="mid"
    )

    memories = []

    for item in result.results:
        memories.append(item.model_dump())

    return memories


# 4. Generate insights from customer history
def reflect_on_customer(customer_id, question):
    client = get_hindsight_client()
    bank_id = f"customer-{customer_id}"

    result = client.reflect(
        bank_id=bank_id,
        query=question,
        budget="low"
    )

    return result.text
