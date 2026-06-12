import sqlite3
import os

DB_PATH = "memory/memory.db"

os.makedirs("memory", exist_ok=True)

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS conversations(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    assistant_message TEXT
)
""")

conn.commit()


def save_memory(user, assistant):
    cursor.execute(
        "INSERT INTO conversations(user_message, assistant_message) VALUES (?, ?)",
        (user, assistant)
    )
    conn.commit()


def get_recent_memories(limit=5):
    cursor.execute(
        "SELECT user_message, assistant_message FROM conversations ORDER BY id DESC LIMIT ?",
        (limit,)
    )

    return cursor.fetchall()