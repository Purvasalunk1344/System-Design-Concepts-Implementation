import argparse
import logging
import signal
import time

import redis
from redis_client import get_client

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

parser = argparse.ArgumentParser()
parser.add_argument("--group", default="workers")
parser.add_argument("--name", default="consumer1")
parser.add_argument("--delay", type=float, default=1.0, help="seconds of fake work per message")
args = parser.parse_args()

log = logging.getLogger(f"{args.group}/{args.name}")
STREAM = "orders"

running = True
def stop(signum, frame):
    global running
    running = False
signal.signal(signal.SIGINT, stop)
signal.signal(signal.SIGTERM, stop)

client = get_client()
try:
    client.xgroup_create(STREAM, args.group, id="0", mkstream=True)
except redis.ResponseError as e:
    if "BUSYGROUP" not in str(e):      # group already exists is fine
        raise

log.info("started")
while running:
    resp = client.xreadgroup(args.group, args.name, {STREAM: ">"}, count=1, block=1000)
    for _, entries in resp or []:
        for msg_id, fields in entries:
            log.info("processing %s %s", msg_id, fields)
            time.sleep(args.delay)             # simulate work
            client.xack(STREAM, args.group, msg_id)
log.info("stopped")