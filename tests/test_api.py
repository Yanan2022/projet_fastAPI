from datetime import datetime

from fastapi.testclient import TestClient

from app.config import APP_VERSION
from app.main import app

client = TestClient(app)  # TestClient is built on httpx


# ---------- /health ----------
def test_health_returns_status_version_timestamp():
    r = client.get("/health")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok"
    assert data["version"] == APP_VERSION
    datetime.fromisoformat(data["timestamp"])  # raises if not a valid timestamp


def test_health_does_not_call_model(monkeypatch):
    def boom(*args, **kwargs):
        raise AssertionError("/health must not call the AI model")

    from app import services

    monkeypatch.setattr(services, "generate_answer", boom)
    monkeypatch.setattr(services, "generate_quiz", boom)
    monkeypatch.setattr(services, "summarise_text", boom)
    assert client.get("/health").status_code == 200


# ---------- /chat ----------
def test_chat_valid():
    r = client.post("/chat", json={"message": "Hello"})
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data["answer"], str) and data["answer"]
    assert "model" in data


def test_chat_empty_message_rejected():
    r = client.post("/chat", json={"message": ""})
    assert r.status_code == 422


def test_chat_missing_field_rejected():
    r = client.post("/chat", json={})
    assert r.status_code == 422


# ---------- /quiz ----------
def test_quiz_valid():
    r = client.post("/quiz", json={"topic": "Python", "num_questions": 4})
    assert r.status_code == 200
    data = r.json()
    assert data["topic"] == "Python"
    assert data["count"] == 4
    assert len(data["questions"]) == 4
    q = data["questions"][0]
    assert {"id", "question", "options", "answer"} <= q.keys()
    assert q["answer"] in q["options"]


def test_quiz_too_many_questions_rejected():
    r = client.post("/quiz", json={"topic": "Python", "num_questions": 50})
    assert r.status_code == 422


# ---------- /summarise ----------
def test_summarise_respects_max_bullets():
    text = "One sentence here. Two sentence here. Three here. Four here."
    r = client.post("/summarise", json={"text": text, "max_bullets": 2})
    assert r.status_code == 200
    data = r.json()
    assert data["bullet_count"] == 2
    assert data["bullets"] == ["One sentence here.", "Two sentence here."]
    assert data["original_length"] == len(text)


def test_summarise_text_too_short_rejected():
    r = client.post("/summarise", json={"text": "short", "max_bullets": 3})
    assert r.status_code == 422
