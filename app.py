import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("tasks.db")
task_cache = {}


def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with connect() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0
            )
            """
        )


def add_task(title):
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Task title cannot be empty")

    with connect() as connection:
        cursor = connection.execute(
            "INSERT INTO tasks (title, done) VALUES (?, 0)",
            (clean_title,)
        )
        task_id = cursor.lastrowid

    task = {"id": task_id, "title": clean_title, "done": False}
    task_cache[task_id] = task
    return task


def get_task(task_id):
    if task_id in task_cache:
        return task_cache[task_id]

    with connect() as connection:
        row = connection.execute(
            "SELECT id, title, done FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

    if row is None:
        return None

    task = {
        "id": row["id"],
        "title": row["title"],
        "done": bool(row["done"])
    }
    task_cache[task_id] = task
    return task


def get_all_tasks():
    with connect() as connection:
        rows = connection.execute(
            "SELECT id, title, done FROM tasks ORDER BY id"
        ).fetchall()

    tasks = [
        {"id": row["id"], "title": row["title"], "done": bool(row["done"])}
        for row in rows
    ]

    for task in tasks:
        task_cache[task["id"]] = task

    return tasks


def mark_task_done(task_id):
    with connect() as connection:
        cursor = connection.execute(
            "UPDATE tasks SET done = 1 WHERE id = ?",
            (task_id,)
        )

    if cursor.rowcount == 0:
        return False

    task_cache.pop(task_id, None)
    return True


def delete_task(task_id):
    with connect() as connection:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

    task_cache.pop(task_id, None)
    return cursor.rowcount > 0


def clear_cache():
    task_cache.clear()


def main():
    initialize_database()
    print("Student Task Manager")
    print("1. Add task")
    print("2. Show tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

    while True:
        choice = input("Choose: ").strip()

        if choice == "1":
            title = input("Task title: ")
            try:
                task = add_task(title)
                print("Added:", task)
            except ValueError as error:
                print(error)
        elif choice == "2":
            for task in get_all_tasks():
                print(task)
        elif choice == "3":
            try:
                task_id = int(input("Task ID: "))
                print("Updated" if mark_task_done(task_id) else "Task not found")
            except ValueError:
                print("Enter a valid number")
        elif choice == "4":
            try:
                task_id = int(input("Task ID: "))
                print("Deleted" if delete_task(task_id) else "Task not found")
            except ValueError:
                print("Enter a valid number")
        elif choice == "5":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    initialize_database()
    main()
