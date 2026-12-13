import os
import time
import pymysql
from flask import Flask, request, jsonify

app = Flask(__name__)


def get_conn():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )


def init_db():
    for _ in range(30):
        try:
            conn = get_conn()
            with conn.cursor() as cur:
                cur.execute(
                    """CREATE TABLE IF NOT EXISTS tasks (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        title VARCHAR(255) NOT NULL,
                        done BOOLEAN NOT NULL DEFAULT FALSE)"""
                )
            conn.close()
            print("Database ready", flush=True)
            return
        except Exception as e:
            print("Waiting for database...", e, flush=True)
            time.sleep(2)
    raise RuntimeError("Database not reachable")


init_db()


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("SELECT id, title, done FROM tasks ORDER BY id DESC")
        rows = cur.fetchall()
    conn.close()
    for r in rows:
        r["done"] = bool(r["done"])
    return jsonify(rows)


@app.route("/api/tasks", methods=["POST"])
def add_task():
    title = (request.get_json(silent=True) or {}).get("title", "").strip()
    if not title:
        return jsonify({"error": "title is required"}), 400
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
    conn.close()
    return jsonify({"message": "created"}), 201


@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def toggle_task(task_id):
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("UPDATE tasks SET done = NOT done WHERE id = %s", (task_id,))
    conn.close()
    return jsonify({"message": "updated"})


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    conn.close()
    return jsonify({"message": "deleted"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)