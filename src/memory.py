import sqlite3


class MemoryManager:

    def __init__(self):
        self.conn = sqlite3.connect(
            "memory.db"
        )

        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS preferences (
            id INTEGER PRIMARY KEY,
            user_name TEXT,
            interest TEXT
        )
        """)

        self.conn.commit()

    def save_preference(
        self,
        user_name,
        interest
    ):
        self.cursor.execute(
            """
            INSERT INTO preferences
            (user_name, interest)
            VALUES (?,?)
            """,
            (user_name, interest)
        )

        self.conn.commit()

    def get_preferences(
        self,
        user_name
    ):
        self.cursor.execute(
            """
            SELECT interest
            FROM preferences
            WHERE user_name=?
            """,
            (user_name,)
        )

        return [
            item[0]
            for item in self.cursor.fetchall()
        ]
