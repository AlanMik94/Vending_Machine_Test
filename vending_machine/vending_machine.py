"""Vending machine balance management.

All prices and amounts are expressed as whole cents (``int``), never as floats.
"""

from vending_machine.product import Product
from vending_machine.purchase_result import (
    InsufficientFunds,
    OutOfStock,
    PurchaseResult,
    Success,
)
from vending_machine.slot import Slot


class VendingMachine:
    """A vending machine that manages inserted money as balance.

    The internal balance is stored as an ``int`` representing whole cents.
    """

    def __init__(self) -> None:
        """Initialize the vending machine with a balance of zero."""
        self._balance = 0
        self._slots: dict[Product, Slot] = {}

    @property
    def balance(self) -> int:
        """Current balance in whole cents."""
        return self._balance

    @property
    def slots(self) -> dict[Product, Slot]:
        """Read-only access to the slot mapping."""
        return self._slots

    def insert_money(self, amount: int) -> None:
        """Add ``amount`` to the balance.

        Raises:
            ValueError: If ``amount`` is negative.
        """
        if amount < 0:
            raise ValueError("amount must not be negative")
        if amount > 0:
            self._balance += amount

    def collect_change(self) -> int:
        """Return the current balance and reset it to zero.

        Returns:
            The balance before resetting, in whole cents.
        """
        current_balance = self._balance
        self._balance = 0
        return current_balance

    def add_slot(self, slot: Slot) -> None:
        """Register a slot for the given product."""
        self._slots[slot.product] = slot

    def purchase(self, product: Product) -> PurchaseResult:
        """Attempt to purchase a product.

        Returns a PurchaseResult variant:
        - Success with change if the product is in stock and the balance covers the price.
        - InsufficientFunds if the balance is less than the product's price.
        - OutOfStock if the product has no slot or the slot is empty.
        """
        slot = self._slots.get(product)
        if slot is None or not slot.is_in_stock:
            return OutOfStock(product)

        if self._balance < product.price:
            return InsufficientFunds(product, self._balance)

        # Successful purchase
        slot.decrement_quantity()
        change = self._balance - product.price
        self._balance = 0
        return Success(product, change)


def format_cents(cents: int) -> str:
    """Return a dollar-formatted string from whole cents.

    Examples:
        >>> format_cents(125)
        '$1.25'
        >>> format_cents(0)
        '$0.00'
        >>> format_cents(200)
        '$2.00'
    """
    dollars, remaining_cents = divmod(cents, 100)
    return f"${dollars}.{remaining_cents:02d}"
