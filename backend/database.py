import sqlite3

DB_NAME = "elearning.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    with open("backend/schema.sql") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
