from fastapi import FastAPI

from app.config import APP_NAME, APP_VERSION
from app.routers import chat, health, quiz, summarise

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Beginner-friendly API with /health, /chat, /quiz and /summarise.",
)

app.include_router(health.router)
app.include_router(chat.router)
app.include_router(quiz.router)
app.include_router(summarise.router)
