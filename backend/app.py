import sqlite3
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def init_db():
    conn = sqlite3.connect("data/spirits.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            spirit TEXT,
            intent TEXT,
            risk_level TEXT,
            status TEXT DEFAULT 'pending'
        )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return {"message": "Spirit Engine is running"}

@app.route("/apply", methods=["POST"])
def apply():
    data = request.json

    name = data.get("name")
    spirit = data.get("spirit")
    intent = data.get("intent")
    risk = data.get("risk_level")

    conn = sqlite3.connect("data/spirits.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO applications (name, spirit, intent, risk_level)
        VALUES (?, ?, ?, ?)
    """, (name, spirit, intent, risk))

    conn.commit()
    conn.close()

    return jsonify({
        "message": f"{name}, your application for {spirit} has been recorded."
    })

@app.route("/applications")
def get_applications():
    conn = sqlite3.connect("data/spirits.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM applications")
    rows = cursor.fetchall()

    conn.close()

    return jsonify(rows)

@app.route("/update_status", methods=["POST"])
def update_status():
    data = request.json
    app_id = data.get("id")
    status = data.get("status")

    conn = sqlite3.connect("data/spirits.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE applications SET status=? WHERE id=?",
        (status, app_id)
    )

    conn.commit()
    conn.close()

    return {"message": "updated"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
