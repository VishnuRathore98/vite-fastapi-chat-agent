from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware

from .routers.auth_routes import auth_router

app = FastAPI(root_path="/api/v1")

LIMIT = 5
WINDOW = 20
# clients = {{"client_id":1234,"accessed_count":3,"timestamp":"01-12-2026:10:53:15"}}
clients = {}  # dict[str, dict]


def is_allowed(client_id: str) -> bool:
    print(f"is_allowed called with client id: {client_id}")
    # # If client_id is not in clients dict:
    if client_id not in clients:
        #   # add client_id, initialize accessed_count with 1 and, attach timestamp
        clients[client_id] = {"accessed_count": 1, "timestamp": datetime.now()}
        #   # return true
        print(datetime.now().second)
        return True
    # # If client_id is in clients dict:
    #   # check if client WINDOW is expired:
    elif (datetime.now().second - clients[client_id]["timestamp"].second) > WINDOW:
        print(datetime.now().second - clients[client_id]["timestamp"].second)
        # If yes:
        #    # Reinitialize the timestamp with current time, and reset the count to 1
        clients[client_id] = {"accessed_count": 1, "timestamp": datetime.now()}
        # return true
        return True
    # If no:
    #    # Check if accessed_count for that client_id is <= LIMIT:
    elif clients[client_id]["accessed_count"] <= LIMIT:
        # If yes:
        #    # increment the accessed_count by 1 and return true
        clients[client_id]["accessed_count"] += 1
        return True
    # If no:
    return False


def rate_limiter(request: Request):
    # get client_id or ip from request
    # check if allowed
    # print(f"rate_limiter called with request: {request}")
    client_ip = str(request.client.host)
    if not is_allowed(client_id=client_ip):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many request, try again after some time",
        )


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
