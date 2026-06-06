import csv
from collections import defaultdict
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path


CSV_FILE = Path("expenses.csv")
REQUIRED_COLUMNS = {"date", "description", "amount"}


def parse_month(date_text):
    for date_format in ("%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(date_text, date_format).strftime("%Y-%m")
        except ValueError:
            pass
    raise ValueError(f"Invalid date: {date_text!r}")


def main():
    if not CSV_FILE.exists():
        print(f"Error: {CSV_FILE} not found.")
        return

    total = Decimal("0")
    monthly_totals = defaultdict(lambda: Decimal("0"))

    with CSV_FILE.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
            expected = ", ".join(sorted(REQUIRED_COLUMNS))
            print(f"Error: {CSV_FILE} must contain columns: {expected}")
            return

        for row_number, row in enumerate(reader, start=2):
            try:
                amount = Decimal(row["amount"])
                month = parse_month(row["date"])
            except (InvalidOperation, ValueError) as error:
                print(f"Error on row {row_number}: {error}")
                return

            total += amount
            monthly_totals[month] += amount

    print(f"Total expenses: ${total:.2f}")
    print("Monthly summary:")

    for month in sorted(monthly_totals):
        print(f"{month}: ${monthly_totals[month]:.2f}")


if __name__ == "__main__":
    main()
