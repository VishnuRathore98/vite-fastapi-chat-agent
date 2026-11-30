import time

from fastapi import Depends, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from .routers.auth_routes import auth_router

app = FastAPI(root_path="/api/v1")

LIMIT = 5
WINDOW = 60
clients = dict[str:str]


def is_allowed(client_id: str) -> bool:
    print(f"is_allowed called with client id: {client_id}")
    return True


def rate_limiter(request: Request):
    is_allowed(client_id="1234")
    print(f"rate_limiter called with request: {request}")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)


@app.get("/", dependencies=[Depends(rate_limiter)])
def root():
    return {"message": "Welcome to the fastapi vite chat-agent"}
