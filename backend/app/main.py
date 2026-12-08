from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.chat_routes import chat_router

from .routers.auth_routes import auth_router
from .utils.rate_limiter import rate_limiter

app = FastAPI(root_path="/api/v1")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(chat_router)


@app.get("/", dependencies=[Depends(rate_limiter)])
def root():
    return {"message": "Welcome to the fastapi vite chat-agent"}
