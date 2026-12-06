from fastapi import APIRouter

from app import services
from app.schemas import ChatRequest, ChatResponse

router = APIRouter(tags=["ai"])


@router.post("/chat", response_model=ChatResponse)
def chat(body: ChatRequest) -> ChatResponse:
    return ChatResponse(
        answer=services.generate_answer(body.message),
        model=services.MODEL_NAME,
    )
