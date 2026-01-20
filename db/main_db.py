from config import path_db
from db import queries
import sqlite3
from datetime import datetime


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.task_table)
    conn.commit()
    conn.close()


def add_task(task):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    task_date = datetime.now().strftime("%d.%m.%Y %H:%M")

    cursor.execute(
        queries.insert_task,
        (task, task_date)
    )

    conn.commit()
    task_id = cursor.lastrowid
    conn.close()

    return task_id, task_date


def update_task(task_id, new_task):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(
        queries.update_task,
        (new_task, task_id)
    )
    conn.commit()
    conn.close()


def delete_task(task_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(
        queries.delete_task,
        (task_id,)
    )
    conn.commit()
    conn.close()

