import sqlite3
from typing import Optional

def init_db():
    conn = sqlite3.connect("medical_chatbot.db", check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_mood (
            user_id TEXT PRIMARY KEY,
            mood TEXT
        )
    """)
    conn.commit()
    return conn

def get_user_mood(conn: sqlite3.Connection, user_id: str) -> Optional[str]:
    cursor = conn.cursor()
    cursor.execute("SELECT mood FROM user_mood WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    return row[0] if row else None

def set_user_mood(conn: sqlite3.Connection, user_id: str, mood: str):
    cursor = conn.cursor()
    if get_user_mood(conn, user_id):
        cursor.execute("UPDATE user_mood SET mood = ? WHERE user_id = ?", (mood, user_id))
    else:
        cursor.execute("INSERT INTO user_mood (user_id, mood) VALUES (?, ?)", (user_id, mood))
    conn.commit()
