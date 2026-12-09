from database.db import get_connection
from models.user import User

def get_all():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM user ORDER BY id DESC").fetchall()
        return [User.from_row(r) for r in rows]