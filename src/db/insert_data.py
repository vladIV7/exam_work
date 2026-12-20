import sqlite3
from .connect import connect_to_db
from .create_tables import make_all_tables
from .select_data import count_rows


def add_student(full_name, age, phone, height):
    try:
        conn = connect_to_db()
        conn.execute(
            "INSERT INTO Students (full_name, age, phone, height) VALUES (?, ?, ?, ?)",
            (full_name, age, phone, height),
        )
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в add_student:", err)


def add_account(login, password, role, student_name=None):
    try:
        conn = connect_to_db()

        conn.execute(
            """INSERT INTO Accounts (login, password, role, student_id)
               VALUES (?, ?, ?, (SELECT id FROM Students WHERE full_name = ?))""",
            (login, password, role, student_name),
        )
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в add_account:", err)


def add_subject(title):
    try:
        conn = connect_to_db()
        conn.execute("INSERT INTO Subjects (title) VALUES (?)", (title,))
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в add_subject:", err)


def add_mark(value, subject_title, student_name):
    try:
        conn = connect_to_db()
        conn.execute(
            """INSERT INTO Marks (value, subject_id, student_id) VALUES (
               ?,
               (SELECT id FROM Subjects WHERE title = ?),
               (SELECT id FROM Students WHERE full_name = ?))""",
            (value, subject_title, student_name),
        )
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в add_mark:", err)


def add_section(title):
    try:
        conn = connect_to_db()
        conn.execute("INSERT INTO Sections (title) VALUES (?)", (title,))
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в add_section:", err)


def add_term(title, description, section_title):
    try:
        conn = connect_to_db()
        conn.execute(
            """INSERT INTO Terms (title, description, section_id) VALUES (
               ?, ?, (SELECT id FROM Sections WHERE title = ?))""",
            (title, description, section_title),
        )
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в add_term:", err)


def fill_database():
    from students_data import dict_group
    from accounts_data import data
    from terms_data import terms

    make_all_tables()
    if count_rows("Students") > 0:
        print("База уже заполнена")
        return

    for name, info in dict_group.items():
        add_student(name, info["возраст"], info["телефон"], info["рост"])
        add_account(name, info["телефон"], "user", name)

    add_account(data["admin"]["login"], data["admin"]["psw"], data["admin"]["role"])

    subjects = []
    for info in dict_group.values():
        for subject in info["оценки"]:
            if subject not in subjects:
                subjects.append(subject)
    for subject in subjects:
        add_subject(subject)

    for name, info in dict_group.items():
        for subject, marks in info["оценки"].items():
            for m in marks:
                add_mark(m, subject, name)

    for section, words in terms.items():
        add_section(section)
        for title, text in words.items():
            add_term(title, text, section)

    print("База данных готова!")


if __name__ == "__main__":
    fill_database()
