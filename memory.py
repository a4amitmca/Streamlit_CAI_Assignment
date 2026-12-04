import sqlite3
from pathlib import Path

DEFAULT_DB = Path(__file__).parent / "data" / "conversation_memory.sqlite3"

class PreferenceMemory:
    """Persistent, user-scoped event preference memory backed by SQLite."""
    def __init__(self, db_path=DEFAULT_DB):
        self.db_path = str(db_path)
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as con:
            con.execute("""
                CREATE TABLE IF NOT EXISTS preferences (
                    user_key TEXT NOT NULL,
                    category TEXT NOT NULL,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (user_key, category)
                )
            """)
            con.execute("""
                CREATE TABLE IF NOT EXISTS turns (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_key TEXT NOT NULL,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def remember_category(self, user_key, category):
        with self._connect() as con:
            con.execute(
                "INSERT INTO preferences(user_key, category) VALUES (?, ?) "
                "ON CONFLICT(user_key, category) DO UPDATE SET updated_at=CURRENT_TIMESTAMP",
                (user_key, category)
            )

    def get_categories(self, user_key):
        with self._connect() as con:
            rows = con.execute(
                "SELECT category FROM preferences WHERE user_key=? ORDER BY updated_at DESC",
                (user_key,)
            ).fetchall()
        return [r[0] for r in rows]

    def save_turn(self, user_key, role, content):
        with self._connect() as con:
            con.execute(
                "INSERT INTO turns(user_key, role, content) VALUES (?, ?, ?)",
                (user_key, role, content)
            )

    def recent_turns(self, user_key, limit=8):
        with self._connect() as con:
            rows = con.execute(
                "SELECT role, content FROM turns WHERE user_key=? ORDER BY id DESC LIMIT ?",
                (user_key, limit)
            ).fetchall()
        return [{"role": r[0], "content": r[1]} for r in reversed(rows)]

    def clear_user(self, user_key):
        with self._connect() as con:
            con.execute("DELETE FROM preferences WHERE user_key=?", (user_key,))
            con.execute("DELETE FROM turns WHERE user_key=?", (user_key,))
