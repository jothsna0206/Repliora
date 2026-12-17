import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "repliora.db"

def get_connection():

    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection

if __name__ == "__main__":

    connection = get_connection()

    print("REPLIORA DATABASE CONNECTED SUCCESSFULLY!")

    connection.close()