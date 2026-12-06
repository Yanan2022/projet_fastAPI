# API Test Report

- **API version:** 0.1.0
- **Date:** 2026-12-06
- **Environment:** local, `uvicorn app.main:app`, Python 3.15, placeholder AI logic

## 1. Endpoints under test

| Endpoint          | Valid input rules                                              | Success response                              |
|-------------------|----------------------------------------------------------------|-----------------------------------------------|
| `GET /health`     | none                                                           | 200 `{status, version, timestamp}`            |
| `POST /chat`      | `message`: string, 1–2000 chars                                | 200 `{answer, model}`                         |
| `POST /quiz`      | `topic`: 2–100 chars; `num_questions`: int 1–10 (default 3)    | 200 `{topic, count, questions[]}`             |
| `POST /summarise` | `text`: 20–10000 chars; `max_bullets`: int 1–10 (default 3)    | 200 `{bullets[], bullet_count, original_length}` |

All POST bodies reject unknown fields (`extra="forbid"`). Validation failures return **422 Unprocessable Content**.

## 2. Manual tests in Swagger UI

How to run: start the server, open http://127.0.0.1:8000/docs, expand the endpoint, click **Try it out**, paste the body, click **Execute**.

### Test M1: valid request, `POST /quiz`

Request body:
```json
{ "topic": "Python", "num_questions": 2 }
```
Expected: **200** and a list of 2 questions.

Actual response (200):
```json
{
  "topic": "Python",
  "count": 2,
  "questions": [
    { "id": 1, "question": "Placeholder question 1 about Python?",
      "options": ["Option A", "Option B", "Option C", "Option D"], "answer": "Option A" },
    { "id": 2, "question": "Placeholder question 2 about Python?",
      "options": ["Option A", "Option B", "Option C", "Option D"], "answer": "Option A" }
  ]
}
```
Result: ✅ Pass

### Test M2: invalid request, `POST /quiz` (too many questions)

Request body:
```json
{ "topic": "Python", "num_questions": 50 }
```
Expected: **422**, error located at `body.num_questions`.

Actual response (422):
```json
{
  "detail": [
    { "type": "less_than_equal", "loc": ["body", "num_questions"],
      "msg": "Input should be less than or equal to 10", "input": 50, "ctx": { "le": 10 } }
  ]
}
```
Result: ✅ Pass

### Additional manual checks

| # | Endpoint          | Body                                         | Expected | Actual | Result |
|---|-------------------|----------------------------------------------|----------|--------|--------|
| M3 | `GET /health`    | –                                            | 200, `status: "ok"`, version, ISO timestamp | 200 `{"status":"ok","version":"0.1.0","timestamp":"2026-12-06T11:27:10.699569Z"}` | ✅ |
| M4 | `POST /chat`     | `{"message": "What is FastAPI?"}`            | 200 with `answer` | 200 `{"answer":"You said: 'What is FastAPI?'. This is a placeholder answer.","model":"placeholder-v0"}` | ✅ |
| M5 | `POST /chat`     | `{"message": ""}`                            | 422 `string_too_short` | 422 `string_too_short` at `body.message` | ✅ |
| M6 | `POST /summarise`| 4-sentence text, `"max_bullets": 3`          | 200, 3 bullets | 200, 3 bullets, `original_length: 127` | ✅ |
| M7 | `POST /summarise`| `{"text": "short", "max_bullets": 3}`        | 422 `string_too_short` | 422 `string_too_short` at `body.text` (min 20) | ✅ |

> The responses above were captured by sending the same HTTP requests that Swagger's **Execute** button sends (with `curl`). Re-run M1 and M2 in the Swagger UI and tick here once confirmed: ☐ M1 ☐ M2

## 3. Validation errors reference

| Endpoint     | Bad input                          | Error `type`          | `loc`                       |
|--------------|------------------------------------|-----------------------|-----------------------------|
| `/chat`      | missing `message`                  | `missing`             | `["body","message"]`        |
| `/chat`      | `""`                               | `string_too_short`    | `["body","message"]`        |
| `/chat`      | > 2000 chars                       | `string_too_long`     | `["body","message"]`        |
| `/quiz`      | `topic` < 2 chars                  | `string_too_short`    | `["body","topic"]`          |
| `/quiz`      | `num_questions` = 0                | `greater_than_equal`  | `["body","num_questions"]`  |
| `/quiz`      | `num_questions` = 50               | `less_than_equal`     | `["body","num_questions"]`  |
| `/quiz`      | `num_questions` = `"abc"`          | `int_parsing`         | `["body","num_questions"]`  |
| `/summarise` | `text` < 20 chars                  | `string_too_short`    | `["body","text"]`           |
| `/summarise` | `max_bullets` = 11                 | `less_than_equal`     | `["body","max_bullets"]`    |
| any POST     | unknown field, e.g. `{"foo": 1}`   | `extra_forbidden`     | `["body","foo"]`            |

## 4. Automated tests (pytest + httpx)

File: `tests/test_api.py`. It uses FastAPI's `TestClient`, which is built on httpx. Run with `pytest -q`.

| Test                                         | Checks                                                 |
|----------------------------------------------|--------------------------------------------------------|
| `test_health_returns_status_version_timestamp` | 200; `status`, `version`, valid ISO `timestamp`      |
| `test_health_does_not_call_model`            | /health still works when every AI function raises      |
| `test_chat_valid`                            | 200; non-empty `answer`                                |
| `test_chat_empty_message_rejected`           | 422                                                    |
| `test_chat_missing_field_rejected`           | 422                                                    |
| `test_quiz_valid`                            | 200; 4 questions with the right shape                  |
| `test_quiz_too_many_questions_rejected`      | 422                                                    |
| `test_summarise_respects_max_bullets`        | 200; exactly 2 bullets, correct `original_length`      |
| `test_summarise_text_too_short_rejected`     | 422                                                    |

Result on 2026-12-06: **9 passed** in 0.53s.
