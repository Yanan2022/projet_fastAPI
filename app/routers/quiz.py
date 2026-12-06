from fastapi import APIRouter

from app import services
from app.schemas import QuizQuestion, QuizRequest, QuizResponse

router = APIRouter(tags=["ai"])


@router.post("/quiz", response_model=QuizResponse)
def quiz(body: QuizRequest) -> QuizResponse:
    questions = [
        QuizQuestion(**q)
        for q in services.generate_quiz(body.topic, body.num_questions)
    ]
    return QuizResponse(topic=body.topic, count=len(questions), questions=questions)
