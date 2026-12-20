import sqlite3
import os


papka = os.path.dirname(os.path.abspath(__file__))
db_file = os.path.join(papka, "exam.db")


def connect_to_db():

    try:
        conn = sqlite3.connect(db_file)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn
    except sqlite3.Error as err:
        print("Не получилось подключиться к базе:", err)
        return None
