"""BudgetLite — expense tracker."""

from datetime import date

import budget
import storage


def read_amount(prompt):
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        print("Please enter a number.")
        return None


def read_month():
    raw = input("Month (YYYY-MM): ").strip()
    try:
        parsed = date.fromisoformat(raw + "-01")
        return parsed.year, parsed.month
    except ValueError:
        print("Use YYYY-MM, for example 2026-09.")
        return None


def print_rows(rows):
    if not rows:
        print("No expenses to show.")
        return
    print("\n{:<12} {:>10} {:<8} {}".format("Date", "Amount", "Cat", "Note"))
    print("-" * 52)
    for row in rows:
        print(
            "{:<12} {:>10.2f} {:<8} {}".format(
                row["date"], row["amount"], row["category"], row["note"][:24]
            )
        )
    print("-" * 52)
    print(f"Total: {budget.grand_total(rows):.2f}")


def do_add(rows):
    date_text = input("Date (YYYY-MM-DD): ").strip()
    amount = read_amount("Amount: ")
    if amount is None:
        return
    print("Categories:", ", ".join(budget.CATEGORIES))
    category = input("Category: ").strip().lower()
    note = input("Note: ").strip()
    ok, message = budget.add_expense(rows, date_text, amount, category, note)
    print(message)
    if ok:
        storage.save_expenses(rows)


def do_month(rows):
    parsed = read_month()
    if parsed is None:
        return
    print_rows(budget.filter_month(rows, parsed[0], parsed[1]))


def do_category(rows):
    category = input("Category: ").strip().lower()
    if category not in budget.CATEGORIES:
        print("Unknown category.")
        return
    print_rows(budget.filter_category(rows, category))


def do_report(rows):
    parsed = read_month()
    if parsed is None:
        return
    text = budget.build_report(rows, parsed[0], parsed[1])
    print("\n" + text)
    path = storage.write_report(text)
    if path:
        print(f"Wrote {path}")


def show_menu():
    print("\n=== BudgetLite ===")
    print("1. Add expense")
    print("2. List all")
    print("3. Filter by month")
    print("4. Filter by category")
    print("5. Write monthly report")
    print("0. Exit")


def main():
    rows = storage.load_expenses()
    print(f"Loaded {len(rows)} expense(s).")
    while True:
        show_menu()
        choice = input("Choose: ").strip()
        if choice == "1":
            do_add(rows)
        elif choice == "2":
            print_rows(rows)
        elif choice == "3":
            do_month(rows)
        elif choice == "4":
            do_category(rows)
        elif choice == "5":
            do_report(rows)
        elif choice == "0":
            storage.save_expenses(rows)
            print("Saved. Bye.")
            break
        else:
            print("Unknown option.")


if __name__ == "__main__":
    main()