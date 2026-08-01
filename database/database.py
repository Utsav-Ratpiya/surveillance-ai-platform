import sqlite3


class DatabaseManager:

    def __init__(self, db_path):

        self.conn = sqlite3.connect(db_path)

        self.cursor = self.conn.cursor()

        self.create_table()

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tracking_logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            object_id INTEGER,
            object_class TEXT,
            is_intrusion INTEGER DEFAULT 0
        )
        """)

        self.conn.commit()

    def insert_log(
            self,
            timestamp,
            object_id,
            object_class,
            is_intrusion=0):

        self.cursor.execute(
            """
            INSERT INTO tracking_logs
            (timestamp, object_id, object_class, is_intrusion)
            VALUES (?, ?, ?, ?)
            """,
            (
                timestamp,
                object_id,
                object_class,
                is_intrusion
            )
        )

        self.conn.commit()