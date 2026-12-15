from fastapi import FastAPI

app = FastAPI(title="library REST_API")

@app.get("/")
def root():
    return {"message": "welcome to Library it's running"}