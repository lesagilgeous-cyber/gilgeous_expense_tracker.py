# Author: Lesa Gilgeous
# Date: 12/12/2026
# Description: Personal Expense Tracker that saves expenses to expenses.txt,
#   reads them back, and displays them in aligned columns.
# Tier attempted: Base
#
# TEST RESULTS (fill in after Step 6)

import os
import datetime

FILENAME = "expenses.txt"

def build_record(description, amount, category):
    """Build one comma-separated record line for the expense file."""
    today = str(datetime.date.today())
    short_description = description[:30].replace(",", " ")  # max 30 chars, no stray commas
    amount_text = f"{amount:.2f}"
    return ",".join([today, short_description, amount_text, category])


def load_records(filename):
    """Read saved expenses from the file and return a list of field lists."""
    records = []
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                records.append(line.split(","))
    except FileNotFoundError:
        return []
    return records


def display_records(records):
    """Print all expense records in aligned columns."""
    if len(records) == 0:
        print("No expenses on record yet.")
        return
    print(f"{'Date':<12}{'Description':<32}{'Amount':>10}  {'Category':<15}")
    print("-" * 70)
    for record in records:
        print(f"{record[0]:<12}{record[1]:<32}{'$' + record[2]:>10}  {record[3]:<15}")


def save_record(filename, line):
    """Append one record line to the expense file."""
    with open(filename, "a") as file:
        file.write(line + "\n")


records = load_records(FILENAME)
print("===== Your Expense Records =====")
display_records(records)

try:
    expense_count = int(input("\nHow many expenses do you want to add? "))
except ValueError:
    print("That wasn't a whole number, so no expenses will be added.")
    expense_count = 0

for number in range(1, expense_count + 1):
    print(f"\n--- Expense {number} ---")
    description = input("Description: ").strip()
    while True:
        try:
            amount = float(input("Amount: "))
            break
        except ValueError:
            print("Please enter a number, like 12.50.")
    category = input("Category: ").strip().title()
    save_record(FILENAME, build_record(description, amount, category))

print("\n===== Updated Expense Records =====")
display_records(load_records(FILENAME))
print(f"\nSaved in: {os.path.abspath(FILENAME)}")