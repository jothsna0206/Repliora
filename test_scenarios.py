
from ai.response_generator import generate_response

scenarios = [
    {
        "name": "Rahul",
        "issue": "My payment was deducted but my order was not placed.",
        "memories": []
    },
    {
        "name": "Priya",
        "issue": "My delivery is delayed again.",
        "memories": [
            "Customer's previous delivery was delayed.",
            "Customer contacted support twice.",
            "Customer prefers email updates."
        ]
    },
    {
        "name": "Rahul",
        "issue": "I cannot log in again.",
        "memories": [
            "Password reset worked temporarily.",
            "Customer experienced the same login problem previously."
        ]
    }
]

for scenario in scenarios:
    print("\nCustomer:", scenario["name"])
    print("Issue:", scenario["issue"])

    answer = generate_response(
        issue=scenario["issue"],
        memories=scenario["memories"],
        customer_name=scenario["name"]
    )

    print("REPLIORA:", answer)
    print("-" * 50)
