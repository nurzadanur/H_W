import sqlite3
import db.queries as queries

def init_db(db_path):
    conn = sqlite3.Connection(db_path)

    cursor = conn.cursor()

    cursor.execute(queries.todo_table)

    cursor.close()
    conn.commit()
    conn.close()

