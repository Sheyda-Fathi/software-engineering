from tests.conftest import make_user

def test_signup_and_login(client):
    response = client.post("/auth/signup", json={"username": "sara", "password": "secret123"})
    assert response.status_code == 201
    assert "password" not in response.json()
    response = client.post("/auth/login", data={"username": "sara", "password": "secret123"})
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"


def test_duplicate_signup_returns_409(client):
    body = {"username": "sara", "password": "secret123"}
    assert client.post("/auth/signup", json=body).status_code == 201
    assert client.post("/auth/signup", json=body).status_code == 409


def test_create_book_requires_token(client):
    response = client.post("/books", json={"title": "Math", "author_id": 1})
    assert response.status_code == 401


def test_create_and_search_books(client, auth_headers, book):
    assert book["author"]["name"] == "Ahmadi"
    found = client.get("/books", params={"q": "math"})
    assert found.status_code == 200
    assert len(found.json()) == 1
    empty = client.get("/books", params={"q": "physics"})
    assert empty.json() == []
    

def test_missing_book_returns_404(client):
    assert client.get("/books/999").status_code == 404


def test_borrow_and_return_flow(client, auth_headers, book):
    loan = client.post("/loans", json={"book_id": book["id"]}, headers=auth_headers)
    assert loan.status_code == 201
    assert loan.json()["returned_at"] is None
    mine = client.get("/loans/me", params={"only_active": True}, headers=auth_headers)
    assert len(mine.json()) == 1
    returned = client.post(f"/loans/{loan.json()['id']}/return", headers=auth_headers)
    assert returned.status_code == 200
    assert returned.json()["returned_at"] is not None
    mine = client.get("/loans/me", params={"only_active": True}, headers=auth_headers)
    assert mine.json() == []


def test_cannot_borrow_when_no_copies_left(client, auth_headers, book):
    assert client.post("/loans", json={"book_id": book["id"]}, headers=auth_headers).status_code == 201
    other_headers = make_user(client, username="ali")
    response = client.post("/loans", json={"book_id": book["id"]}, headers=other_headers)
    assert response.status_code == 409


def test_cannot_return_someone_elses_loan(client, auth_headers, book):
    loan = client.post("/loans", json={"book_id": book["id"]}, headers=auth_headers).json()
    other_headers = make_user(client, username="ali")
    response = client.post(f"/loans/{loan['id']}/return", headers=other_headers)
    assert response.status_code == 403


def test_loans_require_token(client, book):
    assert client.post("/loans", json={"book_id": book["id"]}).status_code == 401
    assert client.get("/loans/me").status_code == 401