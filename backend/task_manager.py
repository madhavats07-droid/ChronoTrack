from datetime import date
from uuid import uuid4
from .file_handler import read_rows, write_rows

FILE = "tasks.csv"
FIELDS = ["id", "title", "category", "priority", "due_date", "estimated_minutes", "completed", "created_at"]

def get_tasks():
    return read_rows(FILE)

def add_task(title, category="Personal", priority="Medium", due_date="", estimated_minutes=30):
    title = title.strip()
    if not title:
        raise ValueError("Task title is required.")
    if priority not in {"Low", "Medium", "High"}:
        raise ValueError("Invalid priority.")
    try:
        minutes = int(estimated_minutes)
    except (TypeError, ValueError):
        raise ValueError("Estimated minutes must be a number.")
    if minutes < 1 or minutes > 1440:
        raise ValueError("Estimated minutes must be between 1 and 1440.")
    row = {"id": str(uuid4()), "title": title, "category": category.strip() or "Personal",
           "priority": priority, "due_date": due_date, "estimated_minutes": str(minutes),
           "completed": "0", "created_at": date.today().isoformat()}
    rows = get_tasks()
    rows.append(row)
    write_rows(FILE, rows, FIELDS)
    return row

def update_task(task_id, **changes):
    rows = get_tasks()
    found = False
    allowed = {"title", "category", "priority", "due_date", "estimated_minutes", "completed"}
    for row in rows:
        if row["id"] == task_id:
            found = True
            for key, value in changes.items():
                if key in allowed:
                    row[key] = str(value)
    if not found:
        raise ValueError("Task not found.")
    write_rows(FILE, rows, FIELDS)
    return next(r for r in rows if r["id"] == task_id)

def delete_task(task_id):
    rows = get_tasks()
    updated = [r for r in rows if r["id"] != task_id]
    if len(updated) == len(rows):
        raise ValueError("Task not found.")
    write_rows(FILE, updated, FIELDS)
