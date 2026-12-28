import os
import sqlite3

API_KEY = "sk-live-1234567890abcdef"


def run_ping(host: str) -> int:
    return os.system("ping -c 1 " + host)


def get_user(conn: sqlite3.Connection, name: str):
    return conn.execute(f"SELECT * FROM users WHERE name = '{name}'").fetchone()
