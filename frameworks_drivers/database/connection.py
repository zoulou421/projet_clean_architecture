import sqlite3
from config import DatabaseConfig


class Database:
    """
    Cercle 4 — Infrastructure SQLite.
    Gère la connexion et crée les tables.
    Utilisée uniquement par sqlite_employee_repo.
    """

    def __init__(self):
        self.db_path  = DatabaseConfig.DB_PATH
        self.timeout  = DatabaseConfig.DB_TIMEOUT
        self._initialize()

    def _initialize(self):
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id         INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT    NOT NULL,
                    last_name  TEXT    NOT NULL,
                    email      TEXT
                )
            """)
            conn.commit()

    def get_connection(self):
        return sqlite3.connect(self.db_path, timeout=self.timeout)
