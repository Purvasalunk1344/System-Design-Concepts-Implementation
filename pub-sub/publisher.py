import json
import logging
import sys
import time
import uuid

from config import CHANNEL
from redis_client import get_client

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("publisher")

def publish(client, channel: str, payload: dict) -> int:
    message = json.dumps({"id": str(uuid.uuid4()), "ts": time.time(), "data": payload})
    receivers = client.publish(channel, message)
    log.info("published to %s, received by %d subscriber(s)", channel, receivers)
    return receivers

if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "hello"
    publish(get_client(), CHANNEL, {"text": text})