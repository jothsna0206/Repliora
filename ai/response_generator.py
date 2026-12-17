
from ai.groq_client import get_groq_client, MODEL_NAME
from ai.prompt_builder import SYSTEM_PROMPT, build_prompt


def generate_response(issue, memories=None, customer_name="Customer"):

    try:
        client = get_groq_client()

        prompt = build_prompt(
            issue,
            memories,
            customer_name
        )

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_completion_tokens=250
        )

        answer = response.choices[0].message.content

        return answer.strip() if answer else "Please try again."

    except Exception as e:
        print("Groq Error:", e)
        return "Our support service is temporarily unavailable."
