from database.db import get_connection
from models.user import User
from typing import Optional

def get_all():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM user ORDER BY id DESC").fetchall()
        return [User.from_row(r) for r in rows]

def find_by_id(user_id):
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM users WHERE id = ?",(user_id)).fetchone()

def find_by_email(name: str, email: str)-> Optional[int]:
    normalized_email = email.strip().lower()
    with get_connection as conn:
        cur = conn.execute("INSERT INTO users (name, email) VALUES(?,?)",(name, normalized_email))
        return cur.lastrowid

def create(name,email):
    with get_connection  as conn:
        cur = conn.execute("INSERT INTO users (name,email) VALUES(?,?)", (name, email))
        return cur.lastrowid

def update(name:str,user_id:int,email:str)->bool:
    with get_connection() as conn:
      cur =  conn.execute("UPDATE users SET name = ?, email =? WHERE id=?",(name,email,user_id))
    return cur.rowcount > 0 

def delete(user_id)->bool:
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM users WHERE id= ?",(user_id))
        return cur.rowcount > 0