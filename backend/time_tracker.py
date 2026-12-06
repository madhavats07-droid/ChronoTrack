from datetime import datetime
from uuid import uuid4
from .file_handler import read_rows, write_rows

FILE = "activities.csv"
FIELDS = ["id", "activity", "category", "start", "end", "duration_minutes"]
_running = None

def get_activities():
    return read_rows(FILE)

def current_activity():
    return _running

def start_activity(activity, category="Study"):
    global _running
    if _running:
        raise ValueError("Stop the current timer before starting another.")
    if not activity.strip():
        raise ValueError("Activity name is required.")
    _running = {"id": str(uuid4()), "activity": activity.strip(), "category": category,
                "started": datetime.now().isoformat(timespec="seconds")}
    return _running

def stop_activity():
    global _running
    if not _running:
        raise ValueError("No timer is currently running.")
    end = datetime.now()
    start = datetime.fromisoformat(_running["started"])
    minutes = max(1, int((end - start).total_seconds() // 60))
    row = {"id": _running["id"], "activity": _running["activity"], "category": _running["category"],
           "start": _running["started"], "end": end.isoformat(timespec="seconds"),
           "duration_minutes": str(minutes)}
    rows = get_activities()
    rows.append(row)
    write_rows(FILE, rows, FIELDS)
    _running = None
    return row
