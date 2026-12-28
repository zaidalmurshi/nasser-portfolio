import os
import sqlite3
from flask import Flask, jsonify

app = Flask(__name__)
DB_PATH = "mock_wallet.db"

@app.route("/")
def index():
    return jsonify({
        "project": "flask-wallet-ui-mock",
        "status": "running",
        "note": "Mock data only - safe for portfolio demo"
    })

@app.route("/accounts")
def accounts():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT id, owner, balance, currency FROM accounts").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port, debug=True)
