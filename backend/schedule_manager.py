from uuid import uuid4
from datetime import datetime
from .file_handler import read_rows, write_rows

FILE = "schedule.csv"
FIELDS = ["id", "title", "day", "start_time", "end_time", "notes"]

def get_schedule():
    return read_rows(FILE)

def add_schedule(title, day, start_time, end_time, notes=""):
    if not title.strip():
        raise ValueError("Event title is required.")
    try:
        start = datetime.strptime(start_time, "%H:%M")
        end = datetime.strptime(end_time, "%H:%M")
    except ValueError:
        raise ValueError("Time must use HH:MM format.")
    if end <= start:
        raise ValueError("End time must be later than start time.")
    rows = get_schedule()
    for item in rows:
        if item["day"] == day:
            a = datetime.strptime(item["start_time"], "%H:%M")
            b = datetime.strptime(item["end_time"], "%H:%M")
            if start < b and end > a:
                raise ValueError(f"Time overlaps with {item['title']}.")
    row = {"id": str(uuid4()), "title": title.strip(), "day": day,
           "start_time": start_time, "end_time": end_time, "notes": notes}
    rows.append(row)
    write_rows(FILE, rows, FIELDS)
    return row

def delete_schedule(schedule_id):
    rows = get_schedule()
    updated = [r for r in rows if r["id"] != schedule_id]
    if len(updated) == len(rows):
        raise ValueError("Schedule item not found.")
    write_rows(FILE, updated, FIELDS)
