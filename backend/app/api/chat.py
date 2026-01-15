import random
import time

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ChatRequest(BaseModel):
    prompt: str


@router.post("/query")
async def chat_with_tutor(data: ChatRequest):
    time.sleep(0.1)  # small delay for tests
    user_msg = data.prompt.lower()

    response = "I'm here."

    if "pass" in user_msg or "مقبول" in user_msg:
        response = "To achieve Pass, focus on clear descriptions and explanations."
    elif "merit" in user_msg or "جيد" in user_msg:
        response = "To achieve Merit, provide analysis and compare approaches."
    elif "distinction" in user_msg or "امتياز" in user_msg:
        response = "For Distinction, provide critical evaluation and evidence-backed solutions."
    else:
        response = "Hi — ask me about BTEC criteria (Pass, Merit, Distinction)."

    return {"response": response}
