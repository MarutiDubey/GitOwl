import os

API_KEY = "sk-live-1234567890abcdef"

def run_ping(host: str):
    return os.system("ping -c 1 " + host)

def get_user(conn, name: str):
    return conn.execute(f"SELECT * FROM users WHERE name = '{name}'").fetchone()
