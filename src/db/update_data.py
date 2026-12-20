import sqlite3
from .connect import connect_to_db


def change_term_description(new_text, section_title, term_title):
    try:
        conn = connect_to_db()
        conn.execute(
            """UPDATE Terms SET description = ? WHERE title = ?
               AND section_id = (SELECT id FROM Sections WHERE title = ?)""",
            (new_text, term_title, section_title),
        )
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в change_term_description:", err)


def change_student_field(field, new_value, full_name):

    allowed = ["age", "phone", "height"]
    if field not in allowed:
        print("Такое поле менять нельзя:", field)
        return
    try:
        conn = connect_to_db()
        conn.execute("UPDATE Students SET " + field + " = ? WHERE full_name = ?", (new_value, full_name))
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в change_student_field:", err)
