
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

expense1 = Expense(
    "2026-12-13",
    "Food",
    "Lunch",
    150
)

print(expense1)