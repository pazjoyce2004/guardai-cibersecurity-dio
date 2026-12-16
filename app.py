import sqlite3
from contextlib import closing


def login(u, p):
    with closing(sqlite3.connect("u.db")) as conn:
        return conn.execute(
            "SELECT * FROM users WHERE u = ? AND p = ?",
            (u, p),
        ).fetchone()
