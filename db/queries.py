

todo_table = """CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task STRING NOT NULL
    );
    """



#c create
create_task = """INSERT INTO tasks (task) VALUES (?);"""

#r read
get_tasks = """SELECT id, task FROM tasks;"""

#u update
update_task = """UPDATE tasks SET task = ? WHERE id = ?;"""

#d delete 
delete_task = """DELETE FROM tasks WHERE id = ?;"""

