print("Testing Groq connection...")
from ai.groq_client import get_groq_client, MODEL_NAME

client = get_groq_client()

response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[
        {"role": "user", "content": "Say hello in one sentence."}
    ],
    max_completion_tokens=100
)

print(response.choices[0].message.content)
