from fastapi import FastAPI
from routes import authRouter

app = FastAPI(title="FastAPI Auth Starter")

app.include_router(authRouter, prefix="/auth", tags=["Authentication"])



@app.get("/health")
async def health_check():
    return {"message": "Service is running smoothly"}