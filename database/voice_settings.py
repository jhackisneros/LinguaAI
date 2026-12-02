import sqlite3

from database.profile import DB_PATH


def init_voice_settings():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS voice_settings (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                gender TEXT NOT NULL,
                speed REAL NOT NULL
            )
        """)


def get_voice_settings():

    init_voice_settings()

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        row = conn.execute(
            "SELECT * FROM voice_settings WHERE id = 1"
        ).fetchone()

        if row:
            return dict(row)

    return {
        "gender": "Femenina",
        "speed": 1.0
    }


def save_voice_settings(gender, speed):

    init_voice_settings()

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT OR REPLACE INTO voice_settings
            (id, gender, speed)
            VALUES (1, ?, ?)
        """, (gender, speed))
