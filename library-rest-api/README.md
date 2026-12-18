# library-rest-api

A REST API for a small library, built with FastAPI, SQLAlchemy and SQLite.
Users can sign up and log in (JWT), browse and search books, and logged-in users can add books and borrow them.

## Features

- Sign up and log in with JWT (password hashing with Argon2, token expiry)
- CRUD for authors and books; write operations need a token
- Search books by title (`GET /books?q=math`)
- Borrow and return books with stock control (409 when no copy is available)
- Automatic API docs at `/docs`
- Tests with pytest and an isolated in-memory database

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env         # Linux/macOS: cp .env.example .env
```

Edit `.env` and set `SECRET_KEY`. Generate one with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Run

```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs, click **Authorize** after signing up and logging in.

## Environment variables

| Name | Description | Default |
|---|---|---|
| `SECRET_KEY` | Key used to sign JWT tokens (required) | none |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime | 30 |

## Endpoints

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | `/auth/signup` | no | Create a user |
| POST | `/auth/login` | no | Get an access token (form data) |
| GET | `/authors`, `/authors/{id}` | no | List or read authors |
| POST, PUT, DELETE | `/authors`, `/authors/{id}` | yes | Create, update, delete authors |
| GET | `/books`, `/books/{id}` | no | List (with `?q=`) or read books |
| POST, PUT, DELETE | `/books`, `/books/{id}` | yes | Create, update, delete books |
| POST | `/loans` | yes | Borrow a book (`{"book_id": 1}`) |
| POST | `/loans/{id}/return` | yes | Return your own loan |
| GET | `/loans/me` | yes | Your loans (`?only_active=true`) |

## Tests

```bash
pip install -r requirements.txt
pytest -v
```

## Project structure

```
app/
  main.py  config.py  database.py  models.py  schemas.py  auth.py
  routers/  auth.py  authors.py  books.py  loans.py
tests/
  conftest.py  test_api.py
```