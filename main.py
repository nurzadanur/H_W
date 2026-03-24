import flet as ft
import sqlite3
from datetime import datetime

# подключение к базе
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT,
    created_at TEXT
)
""")
conn.commit()

def main(page: ft.Page):
    page.title = "My Tasks"
    page.theme_mode = ft.ThemeMode.LIGHT

    def load_data():
        cursor.execute("SELECT text, created_at FROM tasks")
        rows = cursor.fetchall()
        return [f"{t} (добавлено: {d})" for t, d in rows]

    def update_ui():
        tasks_text.value = "\n".join(load_data())
        page.update()

    def add_task(e):
        text = input_field.value.strip()
        if text:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute("INSERT INTO tasks (text, created_at) VALUES (?, ?)", (text, now))
            conn.commit()
            input_field.value = ""
            update_ui()
        else:
            input_field.border_color = ft.colors.RED
            input_field.label = "Не пустая строка!"
        page.update()

    def delete_last(e):
        cursor.execute("DELETE FROM tasks WHERE id = (SELECT MAX(id) FROM tasks)")
        conn.commit()
        update_ui()

    input_field = ft.TextField(label="Введите задачу", expand=True, on_submit=add_task)
    tasks_text = ft.Text()

    send_btn = ft.Button("отправить", on_click=add_task)
    delete_btn = ft.Button("удалить последнее", on_click=delete_last)

    page.add(input_field, send_btn, delete_btn, tasks_text)

    update_ui()

ft.run(main, view=ft.AppView.WEB_BROWSER)