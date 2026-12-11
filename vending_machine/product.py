"""Products sold by the vending machine.

All prices are expressed as whole cents (``int``), never as floats.
"""

from enum import Enum


class Product(Enum):
    """A product the vending machine sells.

    Each member's value is a ``(display_name, price)`` tuple, where
    ``price`` is in whole cents.
    """

    COLA = ("Cola", 125)
    DIET_COLA = ("Diet Cola", 125)
    WATER = ("Water", 100)
    ORANGE_JUICE = ("Orange Juice", 150)
    CHIPS = ("Chips", 100)
    CANDY_BAR = ("Candy Bar", 75)
    GUM = ("Gum", 50)

    @property
    def display_name(self) -> str:
        """Human-readable name of the product."""
        return self.value[0]

    @property
    def price(self) -> int:
        """Price of the product in whole cents."""
        return self.value[1]
