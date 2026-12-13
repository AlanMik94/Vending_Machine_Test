"""VendingMachine model."""

from typing import List

from vending_machine.product import Product
from vending_machine.slot import Slot


DEFAULT_INITIAL_QUANTITY = 10


class VendingMachine:
    """A vending machine that holds one Slot per Product."""

    def __init__(self, initial_quantity: int = DEFAULT_INITIAL_QUANTITY) -> None:
        """Create a new VendingMachine and load its inventory.

        One Slot is created for each Product in the Product enum.
        Each slot starts with *initial_quantity* items.
        """
        self._slots: List[Slot] = [
            Slot(product=product, quantity=initial_quantity)
            for product in Product
        ]

    def get_slots(self) -> List[Slot]:
        """Return a **defensive copy** of the internal slot list.

        Callers receive a new list object so mutating the returned list
        (e.g. ``append``, ``pop``, ``__setitem__``) cannot affect the
        machine's internal inventory.
        """
        return list(self._slots)
