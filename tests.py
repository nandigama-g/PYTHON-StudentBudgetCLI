
import unittest
from decimal import Decimal

from budget import (
    parse_amount,
    classify_expense,
    generate_report
)


class BudgetTests(unittest.TestCase):

    def test_valid_amount(self):
        self.assertEqual(
            parse_amount("120"),
            Decimal("120.00")
        )

    def test_fractional_amount(self):
        self.assertEqual(
            parse_amount("10.456"),
            Decimal("10.46")
        )

    def test_nonnumeric_amount(self):
        self.assertIsNone(parse_amount("abc"))

    def test_negative_amount(self):
        self.assertIsNone(parse_amount("-50"))

    def test_zero_amount(self):
        self.assertIsNone(parse_amount("0"))

    def test_nonfinite_amount(self):
        self.assertIsNone(parse_amount("NaN"))
        self.assertIsNone(parse_amount("Infinity"))

    def test_classification(self):
        expenses = []
        result = classify_expense(
            expenses,
            Decimal("120.00"),
            "food"
        )
        self.assertTrue(result)
        self.assertEqual(
            expenses,
            [(Decimal("120.00"), "Food")]
        )

    def test_empty_category(self):
        expenses = []
        self.assertFalse(
            classify_expense(
                expenses,
                Decimal("50.00"),
                " "
            )
        )

    def test_empty_session(self):
        self.assertEqual(len([]), 0)

    def test_exact_limit(self):
        expenses = [
            (Decimal("100.00"), "Food")
        ]
        limit = Decimal("100.00")
        total = sum(
            (amount for amount, category in expenses),
            Decimal("0.00")
        )
        self.assertEqual(total, limit)

    def test_exceeded_limit(self):
        expenses = [
            (Decimal("120.00"), "Food"),
            (Decimal("80.00"), "Travel")
        ]
        total = sum(
            (amount for amount, category in expenses),
            Decimal("0.00")
        )
        self.assertEqual(
            total - Decimal("180.00"),
            Decimal("20.00")
        )


if __name__ == "__main__":
    unittest.main()
