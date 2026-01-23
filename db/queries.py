# C-R-U-D
# C-Create, R-Read, U-Update, D-Delete

task_table = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    date TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
"""

# Create
insert_task = "INSERT INTO tasks (task, date) VALUES (?, ?)"

# Read
select_task = "SELECT id, task, date, completed FROM tasks"
select_task_completed = "SELECT id, task, date, completed FROM tasks WHERE completed = 1"
select_task_uncompleted = "SELECT id, task, date, completed FROM tasks WHERE completed = 0"

# Update
update_task = "UPDATE tasks SET task = ? WHERE id = ?"

# Delete
delete_task = "DELETE FROM tasks WHERE id = ?"
