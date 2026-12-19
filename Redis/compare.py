import time
import redis
import mysql.connector

# 1. Connect to both
r = redis.Redis(host="127.0.0.1", port=6379, decode_responses=True)
db = mysql.connector.connect(host="127.0.0.1", port=3307, user="app",
                             password="apppass", database="shop", autocommit=True)
cur = db.cursor()

N = 1000

# 2. Functions that do ONE operation each
def redis_put():
    r.set("user:1000", "Asha")

def redis_get():
    r.get("user:1000")

def mysql_put():
    cur.execute("REPLACE INTO users (id, name) VALUES (1000, 'Asha')")

def mysql_get():
    cur.execute("SELECT name FROM users WHERE id = 1000")
    cur.fetchall()

# 3. Run a function N times and print the average time
def measure(label, func):
    start = time.perf_counter()
    for _ in range(N):
        func()
    total = time.perf_counter() - start
    print(f"{label:12} {total / N * 1000:.3f} ms per operation")

def redis_ping():
    r.ping()

measure("Redis PING", redis_ping)

measure("Redis PUT", redis_put)
measure("MySQL PUT", mysql_put)
measure("Redis GET", redis_get)
measure("MySQL GET", mysql_get)
