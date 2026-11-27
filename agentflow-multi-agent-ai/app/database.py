import sqlite3
from app.config import DATABASE_PATH

def get_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS candidate_profiles (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, skills TEXT NOT NULL, preferred_role TEXT, location TEXT, experience_level TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
        conn.execute("CREATE TABLE IF NOT EXISTS search_history (id INTEGER PRIMARY KEY AUTOINCREMENT, query TEXT NOT NULL, result_count INTEGER NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")

def save_profile(profile):
    with get_connection() as conn:
        cur = conn.execute("INSERT INTO candidate_profiles(name, skills, preferred_role, location, experience_level) VALUES (?, ?, ?, ?, ?)", (profile.name, ",".join(profile.skills), profile.preferred_role, profile.location, profile.experience_level))
        return cur.lastrowid

def save_search(query, count):
    with get_connection() as conn:
        conn.execute("INSERT INTO search_history(query, result_count) VALUES (?, ?)", (query, count))
