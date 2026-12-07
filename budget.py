
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

# Parse expense amount
def parse_amount(value):
    try:
        amount = Decimal(value)

        if not amount.is_finite() or amount <= 0:
            return None

        return amount.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

    except InvalidOperation:
        return None


# Classify expense
def classify_expense(expenses, amount, category):
    category = category.strip().title()

    if not category:
        return False

    expenses.append((amount, category))
    return True


# Generate budget report
def generate_report(expenses, limit):
    category_totals = {}
    total = Decimal("0.00")

    for amount, category in expenses:
        total += amount

        if category not in category_totals:
            category_totals[category] = Decimal("0.00")

        category_totals[category] += amount

    print("\n----- BUDGET REPORT -----")

    for category, amount in category_totals.items():
        print(f"{category}: ₹{amount:.2f}")

    print(f"\nTotal expenses: ₹{total:.2f}")
    print(f"Number of expenses: {len(expenses)}")

    if total > limit:
        print("\nWARNING: Budget exceeded!")
        print(f"Over budget by: ₹{total - limit:.2f}")

    if len(expenses) > 0:
        average = total / len(expenses)
        average = average.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )
        print(f"Average expense: ₹{average:.2f}")


# Main program
def main():
    expenses = []

    try:
        limit = Decimal(input("Enter spending limit: "))

        if not limit.is_finite() or limit < 0:
            print("Invalid spending limit.")
            return

        limit = limit.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

    except InvalidOperation:
        print("Invalid spending limit.")
        return

    while True:
        value = input(
            "\nEnter expense amount (or done): "
        ).strip()

        if value.lower() == "done":
            break

        amount = parse_amount(value)

        if amount is None:
            print("Invalid amount! Try again.")
            continue

        category = input("Enter category: ").strip()

        if not classify_expense(expenses, amount, category):
            print("Category cannot be empty.")
            continue

    generate_report(expenses, limit)


if __name__ == "__main__":
    main()
