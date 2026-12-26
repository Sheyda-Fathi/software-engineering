from fastapi import FastAPI

app = FastAPI(title="Fullstack Notes App", description="A simple notes application built with FastAPI and React", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}