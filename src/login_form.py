import sys
sys.dont_write_bytecode = True

import tkinter as tk
from tkinter import messagebox

from db.select_data import get_account
from main_form import open_main_window


entered_user = None


def try_login():
    global entered_user
    login = entry_login.get().strip()
    password = entry_pass.get()

    account = get_account(login)


    if account is not None and account["password"] == password:
        entered_user = login
        if account["role"] == "admin":
            messagebox.showinfo("Вход", "Добро пожаловать, преподаватель!")
        login_window.destroy()
    else:
        again = messagebox.askretrycancel("Ошибка", "Неверный логин или пароль. Попробовать ещё раз?")
        if again:
            entry_login.delete(0, tk.END)
            entry_pass.delete(0, tk.END)
        else:
            login_window.destroy()


def exit_program():
    if messagebox.askokcancel("Выход", "Точно хотите выйти?"):
        login_window.destroy()


login_window = tk.Tk()
login_window.title("Экзамен - вход")
login_window.geometry("360x230")
login_window.configure(bg="#e8f1ea")

label_title = tk.Label(login_window, text="Вход в систему", bg="#e8f1ea",
                       fg="#1e4d2b", font=("Arial", 15, "bold"))
label_title.pack(pady=12)

label1 = tk.Label(login_window, text="Логин:", bg="#e8f1ea", font=("Arial", 11))
label1.pack()
entry_login = tk.Entry(login_window, width=28, font=("Arial", 11), justify="center")
entry_login.pack(pady=3)
entry_login.focus()

label2 = tk.Label(login_window, text="Пароль:", bg="#e8f1ea", font=("Arial", 11))
label2.pack()
entry_pass = tk.Entry(login_window, width=28, font=("Arial", 11), show="*", justify="center")
entry_pass.pack(pady=3)

frame_buttons = tk.Frame(login_window, bg="#e8f1ea")
frame_buttons.pack(pady=12)

btn_cancel = tk.Button(frame_buttons, text="Отмена", width=10, bg="#9aa5a0",
                       fg="white", command=exit_program)
btn_cancel.grid(row=0, column=0, padx=8)

btn_enter = tk.Button(frame_buttons, text="Войти", width=10, bg="#2e7d4f",
                      fg="white", command=try_login)
btn_enter.grid(row=0, column=1, padx=8)


login_window.bind("<Return>", lambda event: try_login())

login_window.mainloop()


if entered_user is not None:
    main_win = open_main_window(entered_user)
    main_win.mainloop()
