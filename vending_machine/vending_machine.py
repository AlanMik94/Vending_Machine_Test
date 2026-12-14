"""Vending machine core model."""

from vending_machine.product import Product
from vending_machine.slot import Slot


class VendingMachine:
    """A vending machine that tracks inserted money and product slots.

    Attributes:
        balance: Current amount of money inserted, in whole cents.
        slots: Mapping from each product to its slot (quantity tracked there).
    """

    def __init__(self) -> None:
        """Initialize a vending machine with default slot quantities."""
        self.balance: int = 0
        self.slots: dict[Product, Slot] = {
            product: Slot(product=product, quantity=5)
            for product in Product
        }

    def insert_money(self, amount: int) -> None:
        """Add *amount* (in cents) to the machine's balance.

        Args:
            amount: Positive integer amount to add.

        Raises:
            ValueError: If *amount* is not positive.
        """
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount

    def get_balance(self) -> int:
        """Return the current balance in cents.

        Returns:
            Current balance as an integer number of cents.
        """
        return self.balance
