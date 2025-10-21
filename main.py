from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from models import ChatResponse
from database import init_db, get_user_mood, set_user_mood
from utils import get_sentiment, get_answer, get_recommendation, translate_text

app = FastAPI()
conn = init_db()

class ChatRequest(BaseModel):
    user_id: str
    question: str
    lang: Optional[str] = "en"

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    # Translate question to English for AI model processing
    question_eng = req.question
    if req.lang != "en":
        question_eng = translate_text(req.question, src=req.lang, tgt="en")

    # Generate answer from the QA model
    answer_eng = get_answer(question_eng)

    # Get sentiment from input question
    sentiment = get_sentiment(question_eng)

    # Save or update mood in DB
    set_user_mood(conn, req.user_id, sentiment)

    # Generate personalized recommendation
    recommendation_eng = get_recommendation(sentiment)

    # Translate back to user language if needed
    answer = answer_eng
    recommendation = recommendation_eng
    if req.lang != "en":
        answer = translate_text(answer_eng, src="en", tgt=req.lang)
        recommendation = translate_text(recommendation_eng, src="en", tgt=req.lang)

    return ChatResponse(
        answer=answer,
        sentiment=sentiment,
        mood=sentiment,
        recommendation=recommendation
    )
