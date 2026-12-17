
from ai.response_generator import generate_response

# First customer interaction
answer = generate_response(
    issue="I cannot log in to my account.",
    memories=[],
    customer_name="Rahul"
)

print("REPLIORA:", answer)


# Returning customer interaction
answer = generate_response(
    issue="I cannot log in again.",
    memories=[
        "Customer previously faced a login issue.",
        "Password reset worked temporarily."
    ],
    customer_name="Rahul"
)

print("\nREPLIORA:", answer)
