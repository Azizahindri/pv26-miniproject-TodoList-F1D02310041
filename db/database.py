import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "todo_data.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT    NOT NULL,
            description TEXT,
            category    TEXT    NOT NULL DEFAULT 'Umum',
            priority    TEXT    NOT NULL DEFAULT 'Sedang',
            due_date    TEXT,
            status      TEXT    NOT NULL DEFAULT 'Belum Dikerjakan',
            created_at  TEXT    NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def create_task(title, description, category, priority, due_date, status="Belum Dikerjakan"):
    conn = get_connection()
    cursor = conn.cursor()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO tasks (title, description, category, priority, due_date, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (title, description, category, priority, due_date, status, created_at))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return task_id


def read_all_tasks(filter_status=None, filter_category=None, filter_priority=None):
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM tasks WHERE 1=1"
    params = []
    if filter_status and filter_status != "Semua":
        query += " AND status = ?"
        params.append(filter_status)
    if filter_category and filter_category != "Semua":
        query += " AND category = ?"
        params.append(filter_category)
    if filter_priority and filter_priority != "Semua":
        query += " AND priority = ?"
        params.append(filter_priority)
    query += " ORDER BY created_at DESC"
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def read_task_by_id(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def update_task(task_id, title, description, category, priority, due_date, status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE tasks
        SET title=?, description=?, category=?, priority=?, due_date=?, status=?
        WHERE id=?
    """, (title, description, category, priority, due_date, status, task_id))
    conn.commit()
    conn.close()


def delete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()


def get_statistics():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM tasks")
    total = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status = 'Selesai'")
    done = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status = 'Belum Dikerjakan'")
    pending = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status = 'Sedang Berjalan'")
    ongoing = cursor.fetchone()[0]
    conn.close()
    return {"total": total, "selesai": done, "belum": pending, "berjalan": ongoing}
