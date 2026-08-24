from fastapi import FastAPI
from src.router.auth import auth_router
from src.router.user import router

app = FastAPI()
app.include_router(router)
app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "API is running"
    }