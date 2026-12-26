"""CSV storage for expenses."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
REPORT_DIR = ROOT / "reports"
CSV_PATH = DATA_DIR / "expenses.csv"
FIELDS = ("date", "amount", "category", "note")


def ensure_folders():
    DATA_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)


def load_expenses():
    ensure_folders()
    if not CSV_PATH.exists():
        return []
    try:
        with CSV_PATH.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            rows = []
            for row in reader:
                try:
                    rows.append(
                        {
                            "date": row["date"],
                            "amount": float(row["amount"]),
                            "category": row["category"],
                            "note": row.get("note", ""),
                        }
                    )
                except (KeyError, TypeError, ValueError):
                    continue
            return rows
    except OSError:
        print("Could not read expenses.csv. Starting empty.")
        return []


def save_expenses(rows):
    ensure_folders()
    try:
        with CSV_PATH.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            for row in rows:
                writer.writerow(
                    {
                        "date": row["date"],
                        "amount": f"{row['amount']:.2f}",
                        "category": row["category"],
                        "note": row["note"],
                    }
                )
    except OSError:
        print("Could not save expenses.csv.")


def write_report(text):
    ensure_folders()
    path = REPORT_DIR / "summary.txt"
    try:
        path.write_text(text, encoding="utf-8")
        return path
    except OSError:
        print("Could not write summary.txt.")
        return None