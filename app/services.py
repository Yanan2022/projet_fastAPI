"""Placeholder "AI" logic.

Every function here is deterministic so the API is easy to test.
Swap these bodies for real model calls later without touching the routers.
"""

import re

MODEL_NAME = "placeholder-v0"


def generate_answer(message: str) -> str:
    return f"You said: '{message}'. This is a placeholder answer."


def generate_quiz(topic: str, num_questions: int) -> list[dict]:
    return [
        {
            "id": i,
            "question": f"Placeholder question {i} about {topic}?",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A",
        }
        for i in range(1, num_questions + 1)
    ]


def summarise_text(text: str, max_bullets: int) -> list[str]:
    """Naive summary: take the first sentences, one per bullet."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    return sentences[:max_bullets]
