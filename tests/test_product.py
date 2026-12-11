import unittest

from vending_machine.product import Product

EXPECTED = {
    "COLA": ("Cola", 125),
    "DIET_COLA": ("Diet Cola", 125),
    "WATER": ("Water", 100),
    "ORANGE_JUICE": ("Orange Juice", 150),
    "CHIPS": ("Chips", 100),
    "CANDY_BAR": ("Candy Bar", 75),
    "GUM": ("Gum", 50),
}


class ProductTest(unittest.TestCase):
    def test_has_exactly_expected_members(self):
        self.assertEqual([member.name for member in Product], list(EXPECTED))
        self.assertEqual(len(Product.__members__), 7)

    def test_display_name(self):
        for name, expected in EXPECTED.items():
            with self.subTest(name=name):
                self.assertEqual(Product[name].display_name, expected[0])

    def test_price_is_positive_int_cents(self):
        for product in Product:
            with self.subTest(product=product.name):
                self.assertIsInstance(product.price, int)
                self.assertNotIsInstance(product.price, bool)
                self.assertGreater(product.price, 0)

    def test_price_value(self):
        for name, expected in EXPECTED.items():
            with self.subTest(name=name):
                self.assertEqual(Product[name].price, expected[1])


if __name__ == "__main__":
    unittest.main()
