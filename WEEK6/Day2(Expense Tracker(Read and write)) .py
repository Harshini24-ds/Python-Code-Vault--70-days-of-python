#expense tracker
import os
import csv
date = input("Enter the date (YYYY-MM-DD): ")
category = input("Enter the category (Food/Travel/Shopping/etc.): ")
amount = input("Enter the amount: ")
notes = input("Any notes: ")

filename = "expensess.csv"

# Check if file exists
file_exists = os.path.isfile(filename)

with open(filename, "a", newline="") as file:
    writer = csv.writer(file)

    # Write header only if file is new
    if not file_exists:
      writer.writerow(["Date", "Category", "Amount", "Notes"])

    # Write the user expense row
    expense = [date, category, amount, notes]
    writer.writerow(expense)

