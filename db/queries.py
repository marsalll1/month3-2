# C-R-U-D
# C-Create, R-Read, U-Update, D-Delete

task_table = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    date TEXT NOT NULL
)
"""

# Create — создание
insert_task = "INSERT INTO tasks (task, date) VALUES (?, ?)"

# Read — просмотр записей
select_task = "SELECT id, task, date FROM tasks"

# Update — обновление записи
update_task = "UPDATE tasks SET task = ? WHERE id = ?"

# Delete — удаление записи
delete_task = "DELETE FROM tasks WHERE id = ?"
