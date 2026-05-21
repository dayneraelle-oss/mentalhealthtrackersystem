# Mental Health Tracker System

This project now includes a FastAPI backend organized around an MVC-style structure:

- `backend/app/models`: SQLAlchemy models and database tables
- `backend/app/schemas`: Pydantic request/response schemas
- `backend/app/routers`: FastAPI controllers/routes
- `backend/app/services`: business logic helpers

The backend exposes fully documented CRUD APIs for moods, triggers, journals, goals, and reminders through FastAPI Swagger at `/docs`.

## Backend setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
cd backend
pip install -r requirements.txt
```

3. Review `backend/.env` if you want to change the database connection.
   By default the app uses SQLite at `backend/mental_health_tracker.db`.
4. Start the server:

```bash
cd backend
uvicorn main:app --reload
```

5. Open the API docs:

```text
http://127.0.0.1:8000/docs
```

## Test and verification

Run the automated backend tests:

```bash
cd backend
pytest app/tests -q
```

Run the smoke-test script against a running server:

```bash
cd backend
python scripts/smoke_test.py
```

The app seeds a demo user with `user_id=1` so the primary entity endpoints are immediately testable.
