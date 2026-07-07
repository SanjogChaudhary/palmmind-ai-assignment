import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


def save_message(session_id: str, role: str, message: str):
    redis_client.rpush(
        session_id,
        f"{role}: {message}"
    )


def get_history(session_id: str):
    return redis_client.lrange(session_id, 0, -1)