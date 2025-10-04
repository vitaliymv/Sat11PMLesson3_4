import sqlite3

def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect("project.db")
    conn.row_factory = sqlite3.Row
    return conn

