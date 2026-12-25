import sqlite3
from datetime import datetime

DB_PATH = "data/results.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            competency TEXT,
            level TEXT,
            score REAL,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_result(student_id, competency, level, score):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO results (student_id, competency, level, score, created_at) VALUES (?, ?, ?, ?, ?)",
        (student_id, competency, level, score, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

def get_results(student_id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT competency, level, score, created_at FROM results WHERE student_id = ?", (student_id,))
    rows = cur.fetchall()
    conn.close()
    return rows

def get_weak_topics(student_id, threshold=0.6):
    rows = get_results(student_id)
    weak = {}
    for comp, level, score, _ in rows:
        if score < threshold:
            weak[comp] = weak.get(comp, 0) + 1
    return sorted(weak.items(), key=lambda x: -x[1])

if __name__ == "__main__":
    init_db()
    print("DB initialized")
