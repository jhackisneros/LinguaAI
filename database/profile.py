import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "linguaai.db"

DEFAULT_PROFILE = {
    "native_language": "Espanol",
    "target_language": "English",
    "accent": "British",
    "target_level": "B2",
    "goal": "General conversation"
}


def init_database():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS user_profile (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                native_language TEXT NOT NULL,
                target_language TEXT NOT NULL,
                accent TEXT NOT NULL,
                target_level TEXT NOT NULL,
                goal TEXT NOT NULL
            )
        """)


def get_profile():

    init_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        row = conn.execute(
            "SELECT * FROM user_profile WHERE id = 1"
        ).fetchone()

        if row:
            return dict(row)

    return DEFAULT_PROFILE.copy()


def save_profile(profile):

    init_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT OR REPLACE INTO user_profile (
                id,
                native_language,
                target_language,
                accent,
                target_level,
                goal
            )
            VALUES (1, ?, ?, ?, ?, ?)
        """, (
            profile["native_language"],
            profile["target_language"],
            profile["accent"],
            profile["target_level"],
            profile["goal"]
        ))
