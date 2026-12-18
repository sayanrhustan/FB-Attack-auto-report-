import sqlite3
from datetime import datetime
from pathlib import Path
DB=Path(__file__).resolve().parent/"sayan_cases.db"
def connect():
    d=sqlite3.connect(DB); d.row_factory=sqlite3.Row; return d
def init_db():
    with connect() as d:
        d.execute("""CREATE TABLE IF NOT EXISTS cases(
        id INTEGER PRIMARY KEY AUTOINCREMENT,target_type TEXT NOT NULL,target TEXT NOT NULL,
        category TEXT NOT NULL,details TEXT NOT NULL,evidence TEXT DEFAULT '',
        status TEXT NOT NULL DEFAULT 'Draft',created_at TEXT NOT NULL)""")
def create_case(kind,target,category,details,evidence=""):
    stamp=datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    with connect() as d:
        c=d.execute("INSERT INTO cases(target_type,target,category,details,evidence,status,created_at) VALUES(?,?,?,?,?,'Draft',?)",(kind,target,category,details,evidence,stamp))
        return c.lastrowid
def list_cases():
    with connect() as d: return d.execute("SELECT * FROM cases ORDER BY id DESC").fetchall()
def get_case(cid):
    with connect() as d: return d.execute("SELECT * FROM cases WHERE id=?",(cid,)).fetchone()
def update_status(cid,status):
    with connect() as d:
        c=d.execute("UPDATE cases SET status=? WHERE id=?",(status,cid)); return c.rowcount>0
def remove_case(cid):
    with connect() as d:
        c=d.execute("DELETE FROM cases WHERE id=?",(cid,)); return c.rowcount>0
def stats():
    keys=("Draft","Ready for manual review","Submitted manually","Resolved","Closed")
    out={"TOTAL CASES":0,**{k:0 for k in keys}}
    with connect() as d:
        out["TOTAL CASES"]=d.execute("SELECT COUNT(*) FROM cases").fetchone()[0]
        for r in d.execute("SELECT status,COUNT(*) n FROM cases GROUP BY status"): out[r["status"]]=r["n"]
    return out
