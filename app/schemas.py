from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=500, description="The user's message to the chatbot")

class ChatResponse(BaseModel):
    answer: str
    input_tokens: int|None
    output_tokens: int|None
    total_tokens: int|None