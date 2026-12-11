# Mini Task/Ticket Tracker (Class 5 Starter Repo)

Starter repository for Module 1 Class 5 (TA-led Integration Sprint).

## Setup

### Option A: Standard Python `venv` + `pip`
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

## Run the App
Start the FastAPI backend (Terminal 1):
```bash
uvicorn app.main:app --reload
```
Open Swagger API docs at `http://127.0.0.1:8000/docs`.

Start the Streamlit UI (Terminal 2):
```bash
streamlit run ui/streamlit_app.py
```

## Run Tests
```bash
pytest -v
```
Baseline out of the box: **2 passed, 3 skipped**.

## Student TODO Checklist
1. Implement `update_ticket()` in `app/db.py` using parameterized SQL (`?` placeholders).
2. Implement `PATCH /tickets/{ticket_id}` in `app/main.py` (return HTTP `404` when the ticket ID does not exist).
3. Add status update controls in `ui/streamlit_app.py` so users can update a ticket from Streamlit.
4. Remove the `@pytest.mark.skip(...)` decorators in `tests/test_tickets.py` and make all 5 tests pass.
5. Keep `.env`, `.venv/`, and `*.db` out of Git, and update this `README.md` with any stretch features you added.
