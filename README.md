# Beginner AI API (FastAPI)

A small FastAPI backend with four endpoints: `/health`, `/chat`, `/quiz`, `/summarise`.
The "AI" logic is placeholder code for now (see `app/services.py`). It always gives the same output for the same input, so it is easy to test.

## Project structure

```
app/
  main.py          # creates the FastAPI app and includes the routers
  config.py        # app name and version
  schemas.py       # Pydantic request/response models (validation rules live here)
  services.py      # placeholder AI logic: replace with real model calls later
  routers/
    health.py      # GET  /health
    chat.py        # POST /chat
    quiz.py        # POST /quiz
    summarise.py   # POST /summarise
tests/
  test_api.py      # pytest + httpx (via FastAPI TestClient)
docs/
  api-test-report.md
requirements.txt
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Endpoints

| Method | Path         | Request body                                   | Response                                      |
|--------|--------------|------------------------------------------------|-----------------------------------------------|
| GET    | `/health`    | –                                              | `{status, version, timestamp}`                |
| POST   | `/chat`      | `{message}` (1–2000 chars)                     | `{answer, model}`                             |
| POST   | `/quiz`      | `{topic}` (2–100 chars), `num_questions` (1–10, default 3) | `{topic, count, questions[]}`     |
| POST   | `/summarise` | `{text}` (20–10000 chars), `max_bullets` (1–10, default 3) | `{bullets[], bullet_count, original_length}` |

`/health` never calls the AI model. Invalid bodies, including unknown extra fields, return **422** with a JSON `detail` list.

## Tests

```bash
pytest -q
```

See `docs/api-test-report.md` for the manual (Swagger) and automated test results.
