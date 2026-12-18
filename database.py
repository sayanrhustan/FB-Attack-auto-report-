import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "sayan_reports.db"

def connect():
    return sqlite3.connect(DB_PATH)

def init_db():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS cases (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                reason TEXT NOT NULL,
                evidence TEXT DEFAULT '',
                status TEXT NOT NULL DEFAULT 'Pending',
                created TEXT NOT NULL
            )
        """)

def add_case(url, reason, evidence):
    with connect() as db:
        cur = db.execute(
            """INSERT INTO cases (url, reason, evidence, created)
               VALUES (?, ?, ?, ?)""",
            (url, reason, evidence,
             datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        return cur.lastrowid

def get_cases():
    with connect() as db:
        return db.execute(
            """SELECT id, url, reason, evidence, status, created
               FROM cases ORDER BY id DESC"""
        ).fetchall()

def update_case(case_id, status):
    with connect() as db:
        cur = db.execute(
            "UPDATE cases SET status = ? WHERE id = ?",
            (status, case_id)
        )
        return cur.rowcount > 0

def delete_case(case_id):
    with connect() as db:
        cur = db.execute("DELETE FROM cases WHERE id = ?", (case_id,))
        return cur.rowcount > 0
