"""Slot model for the vending machine."""

from dataclasses import dataclass

from vending_machine.product import Product


@dataclass
class Slot:
    """A vending machine slot holding a product and its quantity."""

    product: Product
    quantity: int = 0

    def __post_init__(self) -> None:
        """Validate that the starting quantity is not negative."""
        if self.quantity < 0:
            raise ValueError("quantity cannot be negative")

    @property
    def is_in_stock(self) -> bool:
        """Return True if at least one item is left in the slot."""
        return self.quantity > 0

    def decrement_quantity(self) -> None:
        """Remove one item from the slot.

        Raises:
            ValueError: If the slot is already empty.
        """
        if self.quantity <= 0:
            raise ValueError("cannot decrement an empty slot")
        self.quantity -= 1
