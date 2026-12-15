# Communicate with LLM API

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

MODEL_NAME = "gemini-4-hydrogen"

def generate_response(system_instruction: str, customer_message: str, response_schema: dict) -> str:
    """Send a customer message to Gemini and return its response."""

    interaction = client.interactions.create(
        model=MODEL_NAME, system_instruction=system_instruction, input=customer_message, response_format=response_schema, store=False
    )

    if not interaction.output_text:
        raise ValueError("The model returned an empty response")

    return interaction.output_text

