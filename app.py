from flask import Flask, jsonify, request
from flask_cors import CORS
import requests
import sqlite3


app = Flask(__name__)
CORS(app)


def get_db():
    conn = sqlite3.connect("chat.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            content TEXT
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return jsonify({"message": "AI chat is running"})


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data["message"]

    conn = get_db()
    conn.execute("INSERT INTO messages (role, content) VALUES (?, ?)", ("user", user_message))
    conn.commit()

    rows = conn.execute("SELECT role, content FROM messages").fetchall()
    history = []
    for row in rows:
        history.append({"role": row["role"], "content": row["content"]})

    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "llama3.2:1b",
            "messages": history,
            "stream": False,
        },
    )

    ai_reply = response.json()["message"]["content"]

    conn.execute("INSERT INTO messages (role, content) VALUES (?, ?)", ("assistant", ai_reply))
    conn.commit()
    conn.close()

    return jsonify({"reply": ai_reply})


@app.route("/messages", methods=["GET"])
def get_messages():
    conn = get_db()
    rows = conn.execute("SELECT * FROM messages").fetchall()
    conn.close()

    messages = []
    for row in rows:
        messages.append({"id": row["id"], "role": row["role"], "content": row["content"]})

    return jsonify(messages)


@app.route("/messages", methods=["DELETE"])
def clear_messages():
    conn = get_db()
    conn.execute("DELETE FROM messages")
    conn.commit()
    conn.close()

    return jsonify({"message": "Chat cleared"})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)