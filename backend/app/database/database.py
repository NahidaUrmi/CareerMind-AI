
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

DATABASE_PATH = BASE_DIR / "careermind.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            input_type TEXT NOT NULL,
            filename TEXT,
            skills TEXT NOT NULL,
            recommendations TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(input_type, skills, recommendations, filename=None):
    import json

    connection = get_connection()

    connection.execute("""
        INSERT INTO analysis_history
        (input_type, filename, skills, recommendations)
        VALUES (?, ?, ?, ?)
    """, (
        input_type,
        filename,
        json.dumps(skills),
        json.dumps(recommendations)
    ))

    connection.commit()
    connection.close()
