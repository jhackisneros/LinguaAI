import numpy as np
import sqlite3
import json

from database.profile import DB_PATH



def json_converter(obj):

    if isinstance(obj, np.integer):
        return int(obj)

    if isinstance(obj, np.floating):
        return float(obj)

    if isinstance(obj, np.bool_):
        return bool(obj)

    if isinstance(obj, np.ndarray):
        return obj.tolist()

    raise TypeError(
        f"Object of type {type(obj).__name__} is not JSON serializable"
    )

def init_history():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS evaluations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                activity TEXT NOT NULL,
                level TEXT,
                score REAL,
                engine TEXT NOT NULL,
                duration REAL DEFAULT 0,
                details TEXT
            )
        """)


def save_evaluation(
    activity,
    level=None,
    score=None,
    engine="Local",
    duration=0,
    details=None
):

    init_history()

    with sqlite3.connect(DB_PATH) as conn:

        cursor = conn.execute("""
            INSERT INTO evaluations (
                activity,
                level,
                score,
                engine,
                duration,
                details
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            activity,
            level,
            score,
            engine,
            duration,
            json.dumps(
                details or {},
                ensure_ascii=False, default=json_converter
            )
        ))

        return cursor.lastrowid


def get_history():

    init_history()

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT *
            FROM evaluations
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def clear_history():

    init_history()

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("DELETE FROM evaluations")

