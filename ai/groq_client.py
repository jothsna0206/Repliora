
import os
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found in .env file")

# Create Groq client
client = Groq(api_key=api_key)

# AI model
MODEL_NAME = "openai/gpt-oss-20b"

def get_groq_client():
    return client
