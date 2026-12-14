import unittest

from vending_machine.menu_option import MenuOption

EXPECTED = {
    "DISPLAY_PRODUCTS": (1, "Display products"),
    "INSERT_MONEY": (2, "Insert money"),
    "SELECT_PRODUCT": (3, "Select product"),
    "CANCEL": (4, "Cancel and return money"),
    "CHECK_BALANCE": (5, "Check balance"),
    "EXIT": (0, "Exit"),
}


class MenuOptionTest(unittest.TestCase):
    def test_has_exactly_expected_members(self):
        self.assertEqual([member.name for member in MenuOption], list(EXPECTED))
        self.assertEqual(len(MenuOption.__members__), 6)

    def test_number_value(self):
        for name, expected in EXPECTED.items():
            with self.subTest(name=name):
                self.assertEqual(MenuOption[name].number, expected[0])

    def test_description_value(self):
        for name, expected in EXPECTED.items():
            with self.subTest(name=name):
                self.assertEqual(MenuOption[name].description, expected[1])

    def test_types(self):
        for option in MenuOption:
            with self.subTest(option=option.name):
                self.assertIsInstance(option.number, int)
                self.assertNotIsInstance(option.number, bool)
                self.assertIsInstance(option.description, str)

    def test_numbers_are_unique(self):
        numbers = [option.number for option in MenuOption]
        self.assertEqual(len(numbers), len(set(numbers)))

    def test_from_number_returns_matching_option(self):
        for name, expected in EXPECTED.items():
            with self.subTest(name=name):
                self.assertIs(MenuOption.from_number(expected[0]), MenuOption[name])

    def test_from_number_rejects_unknown_number(self):
        for number in (99, -1):
            with self.subTest(number=number):
                with self.assertRaises(ValueError):
                    MenuOption.from_number(number)


if __name__ == "__main__":
    unittest.main()
