# Mini Task/Ticket Tracker

A small full-stack ticket tracker built for Module 1 Class 5 (Integration Sprint).
It pairs a **FastAPI + SQLite** backend with a **Streamlit** UI and a **pytest** test suite.

## Features

- Create tickets with a title, description, and priority (`low`, `medium`, `high`).
- List all saved tickets, newest first.
- Update a ticket's status (`open` → `in_progress` → `done`) and/or priority.
- Request validation with Pydantic: empty titles and invalid priorities/statuses return `422`.
- Parameterized SQLite queries and a `404` response for unknown ticket IDs.
- Streamlit UI with a status dropdown and update button for every ticket.

## Setup

### Option A: Python `venv` + `pip`
```bash
python -m venv .venv
source .venv/bin/activate   # Windows Git Bash: source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
```

### Option B: `uv`
```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
cp .env.example .env
```

`.env`, `.venv/`, and `*.db` are git-ignored and must never be committed.

## Run the App

Start the FastAPI backend (Terminal 1):
```bash
uvicorn app.main:app --reload
```

- API base URL: `http://127.0.0.1:8000`
- Swagger docs: `http://127.0.0.1:8000/docs`

Start the Streamlit UI (Terminal 2):
```bash
streamlit run ui/streamlit_app.py
```

## API Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | Health check, returns `{"status": "ok"}` |
| `GET` | `/tickets` | List all tickets |
| `POST` | `/tickets` | Create a ticket (returns `201`) |
| `PATCH` | `/tickets/{ticket_id}` | Update status and/or priority (returns `404` if missing) |

Example update request:

```bash
curl -X PATCH http://127.0.0.1:8000/tickets/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

## Run Tests

```bash
pytest -v
```

Expected result: **5 passed**. Tests use `tmp_path` so they never touch your local
`tickets.db`.

## Project Structure

```text
app/
  db.py        # SQLite persistence (create, list, get, update)
  main.py      # FastAPI app factory and routes
  schemas.py   # Pydantic request/response models
tests/
  test_tickets.py
ui/
  streamlit_app.py
```
