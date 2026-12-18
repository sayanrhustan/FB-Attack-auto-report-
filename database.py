import sqlite3
from datetime import datetime
from pathlib import Path

DB = Path(__file__).resolve().parent / 'appdata' / 'cases.db'
DB.parent.mkdir(exist_ok=True)

def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS cases(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target_type TEXT NOT NULL, target TEXT NOT NULL,
            category TEXT NOT NULL, details TEXT NOT NULL,
            evidence TEXT DEFAULT '', status TEXT NOT NULL DEFAULT 'Draft',
            created_at TEXT NOT NULL)''')

def create_case(kind, target, category, details, evidence=''):
    stamp = datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %Z')
    with connect() as db:
        cur = db.execute('''INSERT INTO cases
            (target_type,target,category,details,evidence,status,created_at)
            VALUES(?,?,?,?,?,'Draft',?)''', (kind,target,category,details,evidence,stamp))
        return cur.lastrowid

def list_cases():
    with connect() as db:
        return db.execute('SELECT * FROM cases ORDER BY id DESC').fetchall()

def get_case(cid):
    with connect() as db:
        return db.execute('SELECT * FROM cases WHERE id=?',(cid,)).fetchone()

def update_status(cid, status):
    with connect() as db:
        cur = db.execute('UPDATE cases SET status=? WHERE id=?',(status,cid))
        return cur.rowcount > 0

def remove_case(cid):
    with connect() as db:
        cur = db.execute('DELETE FROM cases WHERE id=?',(cid,))
        return cur.rowcount > 0

def stats():
    keys = ('Draft','Ready for manual review','Submitted manually','Resolved','Closed')
    result = {'TOTAL CASES':0, **{k:0 for k in keys}}
    with connect() as db:
        result['TOTAL CASES'] = db.execute('SELECT COUNT(*) FROM cases').fetchone()[0]
        for row in db.execute('SELECT status,COUNT(*) n FROM cases GROUP BY status'):
            result[row['status']] = row['n']
    return result
