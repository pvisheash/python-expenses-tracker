
import csv
from pathlib import Path


# 1. Load expenses from CSV

def load_expenses(path):
    expenses = []

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        print("CSV columns found:", reader.fieldnames)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses



# 2. Calculate overall expenses
def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# 3. Calculate category-wise expenses
def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        cat = expense["category"]
        amount = expense["amount"]

        totals[cat] = totals.get(cat, 0) + amount

    return totals


# 4. Find the biggest expense
def biggest_expense(expenses):
    if not expenses:
        return None

    return max(expenses, key=lambda x: x["amount"])


# 5. Display all expenses
def show_all(expenses):
    print("\nDate        Category       Description              Amount")
    print("-" * 65)

    for expense in expenses:
        print(
            f'{expense["date"]:<11}'
            f'{expense["category"]:<15}'
            f'{expense["description"]:<25}'
            f'{expense["amount"]:>8.2f}'
        )

    print("\nTotal spent:", total_spent(expenses))


# 6. Display category totals
def show_category_totals(expenses):
    print("\nCategory       Amount")
    print("-" * 30)

    for category, amount in totals_by_category(expenses).items():
        print(f"{category:<14} {amount:>8.2f}")

    print("-" * 30)
    print(f'{"TOTAL":<14} {total_spent(expenses):>8.2f}')


# 7. Display biggest expense
def show_biggest_expense(expenses):
    biggest = biggest_expense(expenses)

    if biggest is None:
        print("No expenses found.")
        return

    print("\nBiggest Expense")
    print("----------------------")
    print("Date:", biggest["date"])
    print("Category:", biggest["category"])
    print("Description:", biggest["description"])
    print("Amount:", biggest["amount"])


# 8. Main menu
def main():
    csv_path = Path(__file__).parent / "data" / "expenses.csv"

    try:
        expenses = load_expenses(csv_path)
    except (OSError, ValueError, KeyError) as error:
        print("Error loading expenses:", error)
        return

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_all(expenses)

        elif choice == "2":
            show_category_totals(expenses)

        elif choice == "3":
            show_biggest_expense(expenses)

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
