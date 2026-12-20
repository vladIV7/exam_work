from .connect import connect_to_db


def make_all_tables():
    conn = connect_to_db()
    cur = conn.cursor()


    cur.execute("""
    CREATE TABLE IF NOT EXISTS Students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL UNIQUE,
        age INTEGER NOT NULL,
        phone TEXT NOT NULL,
        height INTEGER NOT NULL
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS Subjects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL UNIQUE
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS Marks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        value INTEGER NOT NULL,
        subject_id INTEGER NOT NULL,
        student_id INTEGER NOT NULL,
        FOREIGN KEY (subject_id) REFERENCES Subjects (id) ON DELETE CASCADE,
        FOREIGN KEY (student_id) REFERENCES Students (id) ON DELETE CASCADE
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS Accounts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        login TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        student_id INTEGER,
        FOREIGN KEY (student_id) REFERENCES Students (id) ON DELETE CASCADE
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS Sections (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL UNIQUE
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS Terms (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        section_id INTEGER NOT NULL,
        FOREIGN KEY (section_id) REFERENCES Sections (id) ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()
