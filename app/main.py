from fastapi import FastAPI, HTTPException
from openai import (
    APIConnectionError,
    APITimeoutError,
    RateLimitError,
    APIStatusError
)

from app.schemas import ChatRequest, ChatResponse
from app.llm_service import generate_response


app = FastAPI(
    title="GenAI Chatbot API",
    description="A chatbot powered by an LLM",
    version="1.0.0"
)


@app.get("/")
async def home():
    return {
        "message": "Welcome to the GenAI Chatbot API"
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        result = await generate_response(request.message)
        return result

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="LLM provider rate limit reached. Try again later."
        )

    except APITimeoutError:
        raise HTTPException(
            status_code=504,
            detail="The LLM provider request timed out."
        )

    except APIConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Unable to connect to the LLM provider."
        )

    except APIStatusError:
        raise HTTPException(
            status_code=502,
            detail="The LLM provider returned an error."
        )