from fastapi import APIRouter

from app import services
from app.schemas import SummariseRequest, SummariseResponse

router = APIRouter(tags=["ai"])


@router.post("/summarise", response_model=SummariseResponse)
def summarise(body: SummariseRequest) -> SummariseResponse:
    bullets = services.summarise_text(body.text, body.max_bullets)
    return SummariseResponse(
        bullets=bullets,
        bullet_count=len(bullets),
        original_length=len(body.text),
    )
