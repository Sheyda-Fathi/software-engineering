from fastapi import FastAPI
from app.routers import books

app = FastAPI(title="library REST_API")
app.include_router(books.router)

@app.get("/")
def root():
    return {"message": "welcome to Library it's running"}