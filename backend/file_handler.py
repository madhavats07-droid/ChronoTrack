import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

def read_rows(filename):
    path = DATA / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text("", encoding="utf-8")
        return []
    with path.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write_rows(filename, rows, fields):
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / filename).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def append_row(filename, row, fields):
    rows = read_rows(filename)
    rows.append(row)
    write_rows(filename, rows, fields)
