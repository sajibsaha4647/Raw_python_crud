import sqlite3
from contextlib import contextmanager

from config import DB_PATH

@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try: 
        yield conn
        conn.commit()
    except Exception:
      conn.rollback()
      raise
    finally:
       conn.close()

def init_db():
   with get_connection() as conn:
      conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
""")