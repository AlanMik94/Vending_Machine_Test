"""Tests for the display_products function."""
import unittest

from vending_machine import Product, Slot, display_products


def _make_slots(in_stock_products: set[Product] | None = None) -> dict[Product, Slot]:
    """Build a slots dict where all products are in stock by default."""
    if in_stock_products is None:
        in_stock_products = set(Product)
    return {
        product: Slot(product=product, quantity=1 if product in in_stock_products else 0)
        for product in Product
    }


class TestDisplayProducts(unittest.TestCase):
    def test_header_present(self):
        slots = _make_slots()
        result = display_products(slots)
        lines = result.split("\n")
        self.assertGreaterEqual(len(lines), 1)
        self.assertIn("Num", lines[0])
        self.assertIn("Name", lines[0])
        self.assertIn("Price", lines[0])
        self.assertIn("Stock", lines[0])

    def test_correct_number_of_rows(self):
        slots = _make_slots()
        result = display_products(slots)
        lines = result.split("\n")
        # 1 header + 1 separator + 7 product rows
        self.assertEqual(len(lines), 9)

    def test_product_numbers(self):
        slots = _make_slots()
        result = display_products(slots)
        lines = result.split("\n")
        for i in range(1, 8):
            self.assertIn(str(i), lines[i + 1])

    def test_product_names(self):
        slots = _make_slots()
        result = display_products(slots)
        lines = result.split("\n")
        expected_names = [
            "Cola",
            "Diet Cola",
            "Water",
            "Orange Juice",
            "Chips",
            "Candy Bar",
            "Gum",
        ]
        for i, name in enumerate(expected_names, start=2):
            self.assertIn(name, lines[i])

    def test_prices_formatted(self):
        slots = _make_slots()
        result = display_products(slots)
        lines = result.split("\n")
        expected_prices = [
            "$1.25",  # COLA
            "$1.25",  # DIET_COLA
            "$1.00",  # WATER
            "$1.50",  # ORANGE_JUICE
            "$1.00",  # CHIPS
            "$0.75",  # CANDY_BAR
            "$0.50",  # GUM
        ]
        for i, price in enumerate(expected_prices, start=2):
            self.assertIn(price, lines[i])

    def test_all_in_stock(self):
        slots = _make_slots()
        result = display_products(slots)
        for line in result.split("\n")[2:]:
            self.assertIn("In Stock", line)

    def test_all_out_of_stock(self):
        slots = _make_slots(in_stock_products=set())
        result = display_products(slots)
        for line in result.split("\n")[2:]:
            self.assertIn("Out of Stock", line)

    def test_mixed_stock(self):
        # COLA and WATER in stock; the rest out of stock
        in_stock = {Product.COLA, Product.WATER}
        slots = _make_slots(in_stock_products=in_stock)
        result = display_products(slots)
        lines = result.split("\n")
        # Line 2 (index 2) is COLA, line 4 (index 4) is WATER
        self.assertIn("In Stock", lines[2])
        self.assertIn("In Stock", lines[4])
        # Lines 3, 5, 6, 7, 8 should be Out of Stock
        for idx in [3, 5, 6, 7, 8]:
            self.assertIn("Out of Stock", lines[idx])


if __name__ == "__main__":
    unittest.main()
