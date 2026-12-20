import tkinter as tk
import tkinter.ttk as ttk
from tkinter import filedialog
from tkinter.messagebox import showinfo, showwarning

from db.select_data import (get_all_students, get_student, get_account,
                               get_marks_of_student, get_all_subjects,
                               get_all_sections, get_terms_of_section, get_term)
from db.insert_data import add_subject, add_mark
from db.delete_data import delete_marks_of_student
from db.update_data import change_term_description, change_student_field



def marks_to_text(rows):

    result = {}
    for row in rows:
        subject = row[0]
        mark = row[1]
        if subject not in result:
            result[subject] = []
        result[subject].append(str(mark))

    lines = []
    for subject, marks in result.items():
        lines.append(subject + ": " + " ".join(marks))
    return "\n".join(lines)


def text_to_marks(text):

    result = {}
    for line in text.strip().split("\n"):
        if ":" not in line:
            continue
        subject, marks_part = line.split(":", 1)
        marks = []
        for ch in marks_part:
            if ch in "2345":
                marks.append(int(ch))
        result[subject.strip()] = marks
    return result


fields = {"возраст": "age", "телефон": "phone", "рост": "height"}


def open_main_window(login):
    account = get_account(login)
    is_admin = account["role"] == "admin"

    window = tk.Tk()
    window.title("Экзамен")
    window.geometry("560x380+300+200")
    window.option_add("*tearOff", False)


    def choose_student(event):

        combo_field.set("")
        combo_field.config(values=["возраст", "телефон", "рост", "оценки"])
        text_results.delete("1.0", tk.END)

    def show_info(event):
        text_results.delete("1.0", tk.END)
        name = combo_student.get()
        what = combo_field.get()
        if what == "оценки":
            rows = get_marks_of_student(name)
            text_results.insert("1.0", marks_to_text(rows))
        else:
            student = get_student(name)
            text_results.insert("1.0", str(student[fields[what]]))

    def save_results():

        if not is_admin:
            showwarning("Нет прав", "Изменять данные может только преподаватель")
            return
        name = combo_student.get()
        what = combo_field.get()
        new_text = text_results.get("1.0", tk.END).strip()
        if name == "" or what == "":
            showwarning("Внимание", "Сначала выберите студента и что менять")
            return

        if what == "оценки":
            new_marks = text_to_marks(new_text)
            delete_marks_of_student(name)
            old_subjects = [s["title"] for s in get_all_subjects()]
            for subject, marks in new_marks.items():
                if subject not in old_subjects:
                    add_subject(subject)
                for m in marks:
                    add_mark(m, subject, name)
        else:
            change_student_field(fields[what], new_text, name)
        showinfo("Готово", "Данные сохранены")


    def choose_section(event):
        combo_term.set("")
        terms_list = get_terms_of_section(combo_section.get())
        combo_term.config(values=[t["title"] for t in terms_list])
        text_terms.delete("1.0", tk.END)

    def choose_term(event):
        term = get_term(combo_section.get(), combo_term.get())
        text_terms.delete("1.0", tk.END)
        if term is not None:
            text_terms.insert("1.0", term["description"])

    def save_term():
        if not is_admin:
            showwarning("Нет прав", "Изменять справочник может только преподаватель")
            return
        if combo_term.get() == "":
            showwarning("Внимание", "Выберите термин")
            return
        new_text = text_terms.get("1.0", tk.END).strip()
        change_term_description(new_text, combo_section.get(), combo_term.get())
        showinfo("Готово", "Описание обновлено")


    def open_file():
        path = filedialog.askopenfilename()
        if path == "":
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
        except Exception as err:
            showwarning("Ошибка", "Не удалось открыть файл: " + str(err))
            return

        current = notebook.index(notebook.select())
        field = text_results if current == 0 else text_terms
        field.delete("1.0", tk.END)
        field.insert("1.0", content)

    def save_file():
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path == "":
            return
        current = notebook.index(notebook.select())
        if current == 0:
            text = combo_student.get() + "\n" + combo_field.get() + "\n" + text_results.get("1.0", tk.END)
        else:
            text = combo_section.get() + "\n" + combo_term.get() + "\n" + text_terms.get("1.0", tk.END)
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        except Exception as err:
            showwarning("Ошибка", "Не удалось сохранить файл: " + str(err))

    def about():
        showinfo("О программе", "Программа для экзамена.\nУчебный проект, 3 курс (SQL и Git).")

    def help_info():
        showinfo("Помощь",
                 "1. Выберите студента и нужные данные.\n"
                 "2. Оценки пишутся так:  Предмет: 4 5 3\n"
                 "3. Менять данные может только преподаватель (admin).\n"
                 "4. Во вкладке Справочник можно читать команды SQL и Git.")

    menubar = tk.Menu(window)
    menu_file = tk.Menu(menubar)
    menu_file.add_command(label="Открыть", command=open_file)
    menu_file.add_command(label="Сохранить", command=save_file)
    menu_file.add_command(label="Выход", command=window.destroy)
    menubar.add_cascade(label="Файл", menu=menu_file)

    menu_help = tk.Menu(menubar)
    menu_help.add_command(label="О программе", command=about)
    menu_help.add_command(label="Помощь", command=help_info)
    menubar.add_cascade(label="Справка", menu=menu_help)
    window.config(menu=menubar)


    notebook = ttk.Notebook(window)
    notebook.pack(expand=True, fill=tk.BOTH)

    tab_results = tk.Frame(notebook)
    tab_terms = tk.Frame(notebook)
    notebook.add(tab_results, text="Результаты")
    notebook.add(tab_terms, text="Справочник")


    tk.Label(tab_results, text="Студент:").pack(pady=(8, 0))
    combo_student = ttk.Combobox(tab_results, width=30, state="readonly",
                                 values=[s["full_name"] for s in get_all_students()])
    combo_student.pack()
    combo_student.bind("<<ComboboxSelected>>", choose_student)

    tk.Label(tab_results, text="Что показать:").pack(pady=(8, 0))
    combo_field = ttk.Combobox(tab_results, width=30, state="readonly")
    combo_field.pack()
    combo_field.bind("<<ComboboxSelected>>", show_info)

    text_results = tk.Text(tab_results, height=8, width=60)
    text_results.pack(pady=8)

    btn_save_results = tk.Button(tab_results, text="Сохранить", command=save_results)
    btn_save_results.pack()


    tk.Label(tab_terms, text="Раздел:").pack(pady=(8, 0))
    combo_section = ttk.Combobox(tab_terms, width=30, state="readonly",
                                 values=[s["title"] for s in get_all_sections()])
    combo_section.pack()
    combo_section.bind("<<ComboboxSelected>>", choose_section)

    tk.Label(tab_terms, text="Термин:").pack(pady=(8, 0))
    combo_term = ttk.Combobox(tab_terms, width=30, state="readonly")
    combo_term.pack()
    combo_term.bind("<<ComboboxSelected>>", choose_term)

    text_terms = tk.Text(tab_terms, height=8, width=60)
    text_terms.pack(pady=8)

    btn_save_term = tk.Button(tab_terms, text="Сохранить", command=save_term)
    btn_save_term.pack()

    return window


if __name__ == "__main__":

    open_main_window("admin").mainloop()
