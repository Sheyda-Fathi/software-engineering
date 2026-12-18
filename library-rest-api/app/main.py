from fastapi import FastAPI
from app import models
from app.database import Base, engine
from app.routers import authors, books,auth,loans

Base.metadata.create_all(bind=engine)
app = FastAPI(title="library REST_API")


app.include_router(auth.router)
app.include_router(authors.router)
app.include_router(books.router)
app.include_router(loans.router)

@app.get("/")
def root():
    return {"message": "welcome to Library it's running"}