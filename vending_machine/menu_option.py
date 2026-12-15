"""Menu options offered by the vending machine's text interface."""

from enum import Enum


class MenuOption(Enum):
    """An option in the vending machine's main menu.

    Each member's value is a ``(number, description)`` tuple, where
    ``number`` is what the user types to choose the option and
    ``description`` is the text shown in the menu.
    """

    DISPLAY_PRODUCTS = (1, "Display products")
    INSERT_MONEY = (2, "Insert money")
    SELECT_PRODUCT = (3, "Select product")
    CANCEL = (4, "Cancel and return money")
    CHECK_BALANCE = (5, "Check balance")
    EXIT = (0, "Exit")

    @property
    def number(self) -> int:
        """Number the user enters to choose this option."""
        return self.value[0]

    @property
    def description(self) -> str:
        """Human-readable description shown in the menu."""
        return self.value[1]

    @classmethod
    def from_number(cls, number: int) -> "MenuOption":
        """Look up a menu option by its number.

        Args:
            number: The number the user entered.

        Returns:
            The menu option with the given number.

        Raises:
            ValueError: If no menu option has the given number.
        """
        for option in cls:
            if option.number == number:
                return option
        raise ValueError(f"No menu option with number {number}")
