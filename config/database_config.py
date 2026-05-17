import os
from dotenv import load_dotenv

load_dotenv()


class DatabaseConfig:
    """Configuration centralisée — lit le fichier .env"""
    DB_PATH    = os.getenv("DB_PATH", "clean.db")
    DB_TIMEOUT = int(os.getenv("DB_TIMEOUT", 30))
