from pydantic import BaseModel

class ChatResponse(BaseModel):
    answer: str
    sentiment: str
    mood: str
    recommendation: str
