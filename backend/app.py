from fastapi import FastAPI

app = FastAPI(
    title="Effective Mobile Test Task",
    description="Микросервис-заглушка для демонстрации развертывания через Nginx и Docker",
    version="1.0.0"
)

@app.get("/api/hello", tags=["API"])
async def hello():
    return {"text": "Hello from Effective Mobile! (FastAPI Version)"}

@app.get("/health", tags=["System"])
async def health_check():
    return {"status": "ok"}