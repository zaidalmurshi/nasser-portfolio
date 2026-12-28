import sqlite3
from pathlib import Path

DB_PATH = Path("mock_wallet.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner TEXT NOT NULL,
            balance REAL NOT NULL,
            currency TEXT NOT NULL
        )
    """)
    cur.execute("DELETE FROM accounts")
    cur.executemany(
        "INSERT INTO accounts (owner, balance, currency) VALUES (?, ?, ?)",
        [
            ("Demo User A", 1250.00, "USD"),
            ("Demo User B", 480.50, "USD"),
            ("Test Account C", 95.00, "USD"),
        ],
    )
    conn.commit()
    conn.close()
    print(f"Seeded mock database at {DB_PATH.resolve()}")

if __name__ == "__main__":
    init_db()
