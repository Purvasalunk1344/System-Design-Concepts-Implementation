import json
import logging
import signal
import time

import redis

from config import CHANNEL
from redis_client import get_client

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("subscriber")

running = True

def stop(signum, frame):
    global running
    running = False

signal.signal(signal.SIGINT, stop)
signal.signal(signal.SIGTERM, stop)

def handle(raw: str) -> None:
    msg = json.loads(raw)
    log.info("got id=%s data=%s", msg["id"], msg["data"])

def run(channel: str) -> None:
    backoff = 1
    while running:
        pubsub = None
        try:
            client = get_client()
            pubsub = client.pubsub(ignore_subscribe_messages=True)
            pubsub.subscribe(channel)
            log.info("subscribed to %s", channel)
            backoff = 1
            while running:
                message = pubsub.get_message(timeout=1.0)   # None on timeout
                if message and message["type"] == "message":
                    handle(message["data"])
        except redis.ConnectionError as e:
            log.warning("connection lost (%s), retrying in %ds", e, backoff)
            time.sleep(backoff)
            backoff = min(backoff * 2, 30)                  # exponential backoff
        finally:
            if pubsub:
                pubsub.close()
    log.info("stopped")

if __name__ == "__main__":
    run(CHANNEL)