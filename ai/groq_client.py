
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found in .env file")

client = Groq(api_key=api_key)

MODEL_NAME = "openai/gpt-oss-20b"


def get_groq_client():
    return client
