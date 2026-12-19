from flask import Flask, request
import redis
import mysql.connector

app = Flask(__name__)          # the backend server
r = redis.Redis(host="127.0.0.1", port=6379, decode_responses=True)

def run_sql(sql, params):
    db = mysql.connector.connect(host="127.0.0.1", port=3307, user="app",
                                 password="apppass", database="shop", autocommit=True)
    cur = db.cursor()
    cur.execute(sql, params)
    rows = cur.fetchall() if cur.with_rows else []
    db.close()
    return rows

@app.get("/users/<int:user_id>")            # read
def get_user(user_id):
    key = f"cache:user:{user_id}"
    name = r.get(key)
    if name is not None:
        return {"name": name, "source": "Redis"}
    rows = run_sql("SELECT name FROM users WHERE id = %s", (user_id,))
    if not rows:
        return {"error": "not found"}, 404
    r.set(key, rows[0][0], ex=60)
    return {"name": rows[0][0], "source": "MySQL"}

@app.put("/users/<int:user_id>")            # update
def update_user(user_id):
    name = request.json["name"]
    run_sql("UPDATE users SET name = %s WHERE id = %s", (name, user_id))
    r.delete(f"cache:user:{user_id}")
    return {"message": "updated"}

app.run(port=5000)