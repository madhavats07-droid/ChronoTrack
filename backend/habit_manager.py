from datetime import date
from .file_handler import read_rows, write_rows

FILE = "habits.csv"
FIELDS = ["name", "category", "target_per_week", "done_dates"]

def get_habits():
    return read_rows(FILE)

def add_habit(name, category="Personal", target_per_week=5):
    name = name.strip()
    if not name:
        raise ValueError("Habit name is required.")
    rows = get_habits()
    if any(r["name"].lower() == name.lower() for r in rows):
        raise ValueError("That habit already exists.")
    row = {"name": name, "category": category, "target_per_week": str(target_per_week), "done_dates": ""}
    rows.append(row)
    write_rows(FILE, rows, FIELDS)
    return row

def mark_habit(name):
    rows = get_habits()
    for row in rows:
        if row["name"] == name:
            dates = [x for x in row["done_dates"].split(";") if x]
            today = date.today().isoformat()
            if today not in dates:
                dates.append(today)
            row["done_dates"] = ";".join(dates)
            write_rows(FILE, rows, FIELDS)
            return row
    raise ValueError("Habit not found.")

def delete_habit(name):
    rows = get_habits()
    updated = [r for r in rows if r["name"] != name]
    if len(updated) == len(rows):
        raise ValueError("Habit not found.")
    write_rows(FILE, updated, FIELDS)
