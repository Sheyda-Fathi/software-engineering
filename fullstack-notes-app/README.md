# Full-stack Notes App

FastAPI + SQLite backend and React frontend. Each user sees only their own notes.

## Backend (run in backend/, Windows CMD)

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env
    uvicorn app.main:app --reload

Set a long random SECRET_KEY in .env before running.

## Frontend (run in frontend/, second terminal)

    npm install
    npm run dev

Open http://localhost:5173