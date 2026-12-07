class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False
        self.ledger.append({"amount": -amount, "description": description})
        return True

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, f"Transfer to {category.name}")
        category.deposit(amount, f"Transfer from {self.name}")
        return True

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = f"{self.name:*^30}"
        lines = [title]

        for item in self.ledger:
            desc = f"{item['description'][:23]:<23}"
            amt = f"{item['amount']:>7.2f}"[:7]
            lines.append(f"{desc}{amt}")

        lines.append(f"Total: {self.get_balance():.2f}")
        return "\n".join(lines)


def create_spend_chart(categories):
    spent_amounts = []
    for category in categories:
        spent = sum(
            -item["amount"] for item in category.ledger if item["amount"] < 0
        )
        spent_amounts.append(spent)

    total_spent = sum(spent_amounts)
    percentages = []
    for spent in spent_amounts:
        if total_spent == 0:
            pct = 0
        else:
            pct = int(((spent / total_spent) * 100) // 10) * 10
        percentages.append(pct)

    lines = ["Percentage spent by category"]

    for level in range(100, -1, -10):
        line = f"{level:>3}|"
        for pct in percentages:
            line += " o " if pct >= level else "   "
        line += " "
        lines.append(line)

    dash_line = "    " + ("-" * (len(categories) * 3 + 1))
    lines.append(dash_line)

    max_len = max((len(cat.name) for cat in categories), default=0)
    for i in range(max_len):
        row = "    "
        for cat in categories:
            if i < len(cat.name):
                row += f" {cat.name[i]} "
            else:
                row += "   "
        row += " "
        lines.append(row)

    return "\n".join(lines)

if __name__ == "__main__":
    food = Category("Food")
    food.deposit(1000, "deposit")
    food.withdraw(10.15, "groceries")
    food.withdraw(15.89, "restaurant and more food for dessert")

    clothing = Category("Clothing")
    food.transfer(50, clothing)
    clothing.withdraw(25.55)

    auto = Category("Auto")
    auto.deposit(1000, "initial deposit")
    auto.withdraw(15)

    print(food)
    print()
    print(create_spend_chart([food, clothing, auto]))