"""Pydantic models for request validation and response shapes."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

# Reject unknown fields so typos in request bodies are reported as errors.
STRICT = ConfigDict(extra="forbid", str_strip_whitespace=True)


# ---------- /health ----------
class HealthResponse(BaseModel):
    status: str = Field(examples=["ok"])
    version: str = Field(examples=["0.1.0"])
    timestamp: datetime


# ---------- /chat ----------
class ChatRequest(BaseModel):
    model_config = STRICT

    message: str = Field(
        min_length=1,
        max_length=2000,
        description="The user's message.",
        examples=["What is FastAPI?"],
    )


class ChatResponse(BaseModel):
    answer: str
    model: str = Field(description="Name of the model that produced the answer.")


# ---------- /quiz ----------
class QuizRequest(BaseModel):
    model_config = STRICT

    topic: str = Field(
        min_length=2,
        max_length=100,
        description="Subject of the quiz.",
        examples=["Python"],
    )
    num_questions: int = Field(
        default=3,
        ge=1,
        le=10,
        description="How many questions to generate (1-10).",
        examples=[3],
    )


class QuizQuestion(BaseModel):
    id: int
    question: str
    options: list[str]
    answer: str


class QuizResponse(BaseModel):
    topic: str
    count: int
    questions: list[QuizQuestion]


# ---------- /summarise ----------
class SummariseRequest(BaseModel):
    model_config = STRICT

    text: str = Field(
        min_length=20,
        max_length=10000,
        description="Text to summarise (20-10000 characters).",
        examples=[
            "FastAPI is a modern web framework for Python. It is fast. "
            "It uses type hints to validate data. It generates docs automatically."
        ],
    )
    max_bullets: int = Field(
        default=3,
        ge=1,
        le=10,
        description="Maximum number of bullet points (1-10).",
        examples=[3],
    )


class SummariseResponse(BaseModel):
    bullets: list[str]
    bullet_count: int
    original_length: int = Field(description="Character count of the input text.")
