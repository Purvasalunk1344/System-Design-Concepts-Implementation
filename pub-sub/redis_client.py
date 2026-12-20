import redis
from config import REDIS_HOST, REDIS_PORT, REDIS_PASSWORD

def get_client() -> redis.Redis:
    return redis.Redis(
        host=REDIS_HOST,
        port=REDIS_PORT,
        password=REDIS_PASSWORD,
        decode_responses=True,        # return str instead of bytes
        socket_connect_timeout=5,
        health_check_interval=30,     # detect dead connections
    )