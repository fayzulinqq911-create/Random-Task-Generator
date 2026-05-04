import tkinter as tk
from tkinter import messagebox
import random
import json
import os

FILE_NAME = "tasks.json"

# Предопределённые задачи
tasks = [
    {"text": "Прочитать статью", "type": "учёба"},
    {"text": "Сделать зарядку", "type": "спорт"},
    {"text": "Ответить на письма", "type": "работа"},
    {"text": "Повторить Python", "type": "учёба"},
    {"text": "Прогулка 30 минут", "type": "спорт"}
]

history = []


# ---------- Сохранение / загрузка ----------
def save_history():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)


def load_history():
    global history
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            history = json.load(f)
            update_history_list()


# ---------- UI обновление ----------
def update_history_list(filtered=None):
    listbox.delete(0, tk.END)
    data = filtered if filtered is not None else history

    for item in data:
        listbox.insert(tk.END, f"{item['text']} ({item['type']})")


# ---------- Генерация задачи ----------
def generate_task():
    task = random.choice(tasks)
    history.append(task)
    update_history_list()
    save_history()


# ---------- Добавление новой задачи ----------
def add_task():
    text = entry_task.get().strip()
    task_type = type_var.get()

    if text == "":
        messagebox.showerror("Ошибка", "Задача не может быть пустой!")
        return

    tasks.append({"text": text, "type": task_type})
    entry_task.delete(0, tk.END)
    messagebox.showinfo("Успешно", "Задача добавлена!")


# ---------- Фильтрация ----------
def filter_tasks():
    selected = filter_var.get()

    if selected == "все":
        update_history_list()
    else:
        filtered = [t for t in history if t["type"] == selected]
        update_history_list(filtered)


# ---------- GUI ----------
root = tk.Tk()
root.title("Random Task Generator")
root.geometry("450x500")


# Кнопка генерации
btn_generate = tk.Button(root, text="Сгенерировать задачу", command=generate_task)
btn_generate.pack(pady=10)


# Добавление задачи
entry_task = tk.Entry(root, width=40)
entry_task.pack(pady=5)

type_var = tk.StringVar(value="учёба")

tk.OptionMenu(root, type_var, "учёба", "спорт", "работа").pack()

btn_add = tk.Button(root, text="Добавить задачу", command=add_task)
btn_add.pack(pady=5)


# Фильтр
filter_var = tk.StringVar(value="все")

tk.Label(root, text="Фильтр истории").pack()

tk.OptionMenu(root, filter_var, "все", "учёба", "спорт", "работа").pack()

btn_filter = tk.Button(root, text="Применить фильтр", command=filter_tasks)
btn_filter.pack(pady=5)


# История
listbox = tk.Listbox(root, width=50, height=15)
listbox.pack(pady=10)


# Загрузка истории при старте
load_history()

root.mainloop()