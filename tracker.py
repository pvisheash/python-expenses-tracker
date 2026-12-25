import db
class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return (
            f"Date: {self.date} | "
            f"Category: {self.category} | "
            f"Description: {self.description} | "
            f"Amount: ₹{self.amount:.2f}"
        )
    
class ExpenseTracker:

    def add_expense(self, date, category, description, amount):
        return db.add_expense(
            date, category, description, amount
        )

    def get_all(self):
        return [
            Expense(
                item["date"],
                item["category"],
                item["description"],
                item["amount"]
            )
            for item in db.get_all()
        ]

    def totals_by_category(self, month=None):
        return db.totals_by_category(month)
