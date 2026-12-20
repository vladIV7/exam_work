import sqlite3
from .connect import connect_to_db


def delete_marks_of_student(full_name):

    try:
        conn = connect_to_db()
        conn.execute(
            "DELETE FROM Marks WHERE student_id = (SELECT id FROM Students WHERE full_name = ?)",
            (full_name,),
        )
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        print("Ошибка в delete_marks_of_student:", err)
