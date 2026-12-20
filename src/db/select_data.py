import sqlite3
from .connect import connect_to_db


def get_all_students():
    try:
        conn = connect_to_db()
        rows = conn.execute("SELECT * FROM Students ORDER BY full_name").fetchall()
        conn.close()
        return rows
    except sqlite3.Error as err:
        print("Ошибка в get_all_students:", err)
        return []


def get_student(full_name):
    try:
        conn = connect_to_db()
        row = conn.execute("SELECT * FROM Students WHERE full_name = ?", (full_name,)).fetchone()
        conn.close()
        return row
    except sqlite3.Error as err:
        print("Ошибка в get_student:", err)
        return None


def get_account(login):

    try:
        conn = connect_to_db()
        row = conn.execute("SELECT * FROM Accounts WHERE login = ?", (login,)).fetchone()
        conn.close()
        return row
    except sqlite3.Error as err:
        print("Ошибка в get_account:", err)
        return None


def get_marks_of_student(full_name):

    try:
        conn = connect_to_db()
        rows = conn.execute(
            """SELECT Subjects.title, Marks.value FROM Marks
               JOIN Subjects ON Marks.subject_id = Subjects.id
               JOIN Students ON Marks.student_id = Students.id
               WHERE Students.full_name = ?
               ORDER BY Subjects.title, Marks.id""",
            (full_name,),
        ).fetchall()
        conn.close()
        return rows
    except sqlite3.Error as err:
        print("Ошибка в get_marks_of_student:", err)
        return []


def get_all_subjects():
    try:
        conn = connect_to_db()
        rows = conn.execute("SELECT * FROM Subjects").fetchall()
        conn.close()
        return rows
    except sqlite3.Error as err:
        print("Ошибка в get_all_subjects:", err)
        return []


def get_all_sections():
    try:
        conn = connect_to_db()
        rows = conn.execute("SELECT * FROM Sections").fetchall()
        conn.close()
        return rows
    except sqlite3.Error as err:
        print("Ошибка в get_all_sections:", err)
        return []


def get_terms_of_section(section_title):
    try:
        conn = connect_to_db()
        rows = conn.execute(
            """SELECT * FROM Terms
               WHERE section_id = (SELECT id FROM Sections WHERE title = ?)""",
            (section_title,),
        ).fetchall()
        conn.close()
        return rows
    except sqlite3.Error as err:
        print("Ошибка в get_terms_of_section:", err)
        return []


def get_term(section_title, term_title):

    try:
        conn = connect_to_db()
        row = conn.execute(
            """SELECT * FROM Terms WHERE title = ?
               AND section_id = (SELECT id FROM Sections WHERE title = ?)""",
            (term_title, section_title),
        ).fetchone()
        conn.close()
        return row
    except sqlite3.Error as err:
        print("Ошибка в get_term:", err)
        return None


def count_rows(table_name):

    conn = connect_to_db()
    n = conn.execute("SELECT COUNT(*) FROM " + table_name).fetchone()[0]
    conn.close()
    return n
