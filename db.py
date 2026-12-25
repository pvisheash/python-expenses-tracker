import csv
import sqlite3

def get_connection():
    conn = sqlite3.connect("expenses.db")
    conn.row_factory = sqlite3.Row

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            UNIQUE(date, category, description, amount)
        )
    """)

    conn.commit()

    return conn

def add_expense(date, category, description, amount):
    conn = get_connection()

    try:
        cursor = conn.execute("""
            INSERT OR IGNORE INTO expenses
            (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (date, category, description, amount))

        conn.commit()
        return cursor.rowcount == 1

    finally:
        conn.close()


def get_all():
    conn = get_connection()

    try:
        rows = conn.execute("""
            SELECT * FROM expenses
            ORDER BY date
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def totals_by_category(month=None):
    conn = get_connection()

    try:
        if month:
            rows = conn.execute("""
                SELECT category, SUM(amount) AS total
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
            """, (month + "%",)).fetchall()

        else:
            rows = conn.execute("""
                SELECT category, SUM(amount) AS total
                FROM expenses
                GROUP BY category
            """).fetchall()

        return {row["category"]: row["total"] for row in rows}

    finally:
        conn.close()

def import_csv(path):
    imported = 0
    skipped = 0

    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required = {"date", "category", "description", "amount"}

            if not reader.fieldnames or not required.issubset(reader.fieldnames):
                raise ValueError("Missing CSV columns")

            for row in reader:
                try:
                    date = row["date"].strip()
                    category = row["category"].strip()
                    description = row["description"].strip()
                    amount = float(row["amount"])

                    if not date or not category or not description or amount < 0:
                        raise ValueError("Invalid expense")

                    if add_expense(date, category, description, amount):
                        imported += 1
                    else:
                        skipped += 1

                except (ValueError, TypeError, AttributeError):
                    skipped += 1

    except (OSError, csv.Error, ValueError) as error:
        print(f"Import failed: {error}")
        return

    print(f"Import completed: {imported} added, {skipped} skipped.")
