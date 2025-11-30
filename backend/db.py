import sqlite3

database_path = './data/app.db'

def init_db():
    with sqlite3.connect(database_path) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS completions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                completion TEXT NOT NULL,
                text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(text, completion)
            )
        """)

        conn.commit()

def insert_completion(text: str, completion: str):
    with sqlite3.connect(database_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO completions (text, completion) VALUES (?, ?)",
            (text, completion,)
        )
        conn.commit()

        return cursor.lastrowid

def get_recent_completions(text: str):
    with sqlite3.connect(database_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT completion FROM completions WHERE text = ? ORDER BY created_at DESC LIMIT 5",
            (text,)
        )

        return cursor.fetchall()
