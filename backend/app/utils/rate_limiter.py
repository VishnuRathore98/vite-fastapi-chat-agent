import redis
from fastapi import HTTPException, Request, status

redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)

LIMIT = 3
WINDOW = 6


# Redis version
def is_allowed(client_id: str) -> bool:
    key = f"rate:{client_id}"

    count = redis_client.incr(key)
    if count == 1:
        redis_client.expire(key, WINDOW)

    return count <= LIMIT


def rate_limiter(request: Request):
    # get client_id or ip from request
    # check if allowed

    client_ip = str(request.client.host)
    if not is_allowed(client_id=client_ip):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many request, try again after some time",
        )


# Manual version

# clients = {{"client_id":1234,"accessed_count":3,"timestamp":"01-12-2026:10:53:15"}}
# clients = {}  # dict[str, dict]


# def is_allowed(client_id: str) -> bool:
#     print(f"clients: {clients}")
#     # # If client_id is not in clients dict:
#     if client_id not in clients:
#         #   # add client_id, initialize accessed_count with 1 and, attach timestamp
#         clients[client_id] = {"accessed_count": 1, "timestamp": time.time()}
#         #   # return true

#         return True
#     # # If client_id is in clients dict:
#     #   # check if client WINDOW is expired:
#     elif (time.time() - clients[client_id]["timestamp"]) > WINDOW:
#         # If yes:
#         #    # Reinitialize the timestamp with current time, and reset the count to 1
#         clients[client_id] = {"accessed_count": 1, "timestamp": time.time()}
#         # return true
#         return True
#     # If no:
#     #    # Check if accessed_count for that client_id is <= LIMIT:
#     elif clients[client_id]["accessed_count"] <= LIMIT:
#         # If yes:
#         #    # increment the accessed_count by 1 and return true
#         clients[client_id]["accessed_count"] += 1
#         return True
#     # If no:
#     return False
