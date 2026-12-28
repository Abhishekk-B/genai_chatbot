import os

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-6-luna")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY is not configured")

client = AsyncOpenAI(
    api_key=api_key,
    timeout=30.0,
    max_retries=2
)


async def generate_response(user_message: str):
    response = await client.responses.create(
        model=model,
        instructions=(
            "You are a helpful AI assistant. "
            "Give accurate, clear and practical answers."
        ),
        input=user_message,
        max_output_tokens=800
    )

    return {
        "answer": response.output_text,
        "input_tokens": (
            response.usage.input_tokens if response.usage else None
        ),
        "output_tokens": (
            response.usage.output_tokens if response.usage else None
        ),
        "total_tokens": (
            response.usage.total_tokens if response.usage else None
        )
    }