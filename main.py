
import argparse
import db
from tracker import ExpenseTracker

tracker = ExpenseTracker()



def import_command(args):
    try:
        result = db.import_csv(args.path)

        if result is None:
            return

        added, skipped = result
        print(f"Import completed: {added} added, {skipped} skipped.")

    except FileNotFoundError:
        print("Error: CSV file not found.")
    except (ValueError, KeyError) as e:
        print(f"Error importing CSV: {e}")
    except Exception as e:
        print(f"Error: {e}")


def summary_command(args):
    try:
        totals = tracker.totals_by_category(args.month)

        if not totals:
            print("No expenses found.")
            return

        print("\nExpense Summary")
        print("--------------------")

        for category, total in totals.items():
            print(f"{category:<15} ₹{total:.2f}")

    except Exception as e:
        print(f"Error: {e}")


def add_command(args):
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category: ")
        description = input("Enter description: ")
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Error: Amount must be positive.")
            return

        tracker.add_expense(date, category, description, amount)
        print("Expense added successfully!")

    except ValueError:
        print("Error: Please enter a valid amount.")
    except Exception as e:
        print(f"Error: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Python Expense Tracker"
    )

    subparsers = parser.add_subparsers(dest="command")

    import_parser = subparsers.add_parser("import")
    import_parser.add_argument("path")
    import_parser.set_defaults(func=import_command)

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("--month")
    summary_parser.set_defaults(func=summary_command)

    add_parser = subparsers.add_parser("add")
    add_parser.set_defaults(func=add_command)

    args = parser.parse_args()

    if args.command:
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
