"""Expense rules and reports."""

from collections import defaultdict
from datetime import datetime

CATEGORIES = ("food", "rent", "travel", "bills", "other")


def parse_date(text):
    try:
        return datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None


def add_expense(rows, date_text, amount, category, note):
    day = parse_date(date_text)
    if day is None:
        return False, "Date must be YYYY-MM-DD."
    if amount <= 0:
        return False, "Amount must be greater than 0."
    if category not in CATEGORIES:
        return False, "Unknown category."
    rows.append(
        {
            "date": day.isoformat(),
            "amount": round(amount, 2),
            "category": category,
            "note": note.strip(),
        }
    )
    return True, "Expense saved."


def filter_month(rows, year, month):
    return [
        row
        for row in rows
        if parse_date(row["date"]).year == year
        and parse_date(row["date"]).month == month
    ]


def filter_category(rows, category):
    return [row for row in rows if row["category"] == category]


def totals_by_category(rows):
    totals = defaultdict(float)
    for row in rows:
        totals[row["category"]] += row["amount"]
    return dict(totals)


def grand_total(rows):
    return sum(row["amount"] for row in rows)


def build_report(rows, year, month):
    month_rows = filter_month(rows, year, month)
    lines = [
        f"BudgetLite summary — {year:04d}-{month:02d}",
        f"Items: {len(month_rows)}",
        f"Total: {grand_total(month_rows):.2f}",
        "",
        "By category:",
    ]
    totals = totals_by_category(month_rows)
    if not totals:
        lines.append("  (none)")
    else:
        for name in CATEGORIES:
            if name in totals:
                lines.append(f"  {name:<8} {totals[name]:.2f}")
    return "\n".join(lines) + "\n"