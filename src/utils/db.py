import sqlite3
from pathlib import Path
def get_connection(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn
def execute_script(conn: sqlite3.Connection, script_path: Path) -> None:
    conn.executescript(script_path.read_text())
    conn.commit()
