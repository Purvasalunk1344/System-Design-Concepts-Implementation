import logging
import sys

from redis_client import get_client

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("stream_producer")

STREAM = "orders"

if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "hello"
    client = get_client()
    msg_id = client.xadd(STREAM, {"text": text}, maxlen=10000, approximate=True)
    log.info("added id=%s", msg_id)