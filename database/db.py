import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "spendly.db")

CATEGORIES = ["Food", "Transport", "Bills", "Health", "Entertainment", "Shopping", "Other"]


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, created_at TEXT DEFAULT (strftime('%Y-%m-%d %H:%M:%S', 'now')))")
    cursor.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL, amount REAL NOT NULL, category TEXT NOT NULL, date TEXT NOT NULL, description TEXT, created_at TEXT DEFAULT (strftime('%Y-%m-%d %H:%M:%S', 'now')), FOREIGN KEY (user_id) REFERENCES users(id))")
    conn.commit()
    conn.close()


def seed_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) as count FROM users")
    if cursor.fetchone()["count"] > 0:
        conn.close()
        return
    password_hash = generate_password_hash("demo123")
    cursor.execute("INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)", ("Demo User", "demo@spendly.com", password_hash))
    user_id = cursor.lastrowid
    expenses = [
        (user_id, 150.00, "Food", "2026-05-01", "Grocery shopping"),
        (user_id, 45.50, "Transport", "2026-05-02", "Uber to office"),
        (user_id, 200.00, "Bills", "2026-05-02", "Electricity bill"),
        (user_id, 35.00, "Health", "2026-05-03", "Pharmacy"),
        (user_id, 85.00, "Entertainment", "2026-05-03", "Movie tickets"),
        (user_id, 120.00, "Shopping", "2026-05-04", "Clothes"),
        (user_id, 55.00, "Food", "2026-05-04", "Restaurant dinner"),
        (user_id, 25.00, "Other", "2026-05-04", "Random purchase"),
    ]
    cursor.executemany("INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)", expenses)
    conn.commit()
    conn.close()
