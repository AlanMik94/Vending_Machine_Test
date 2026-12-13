"""Vending machine that manages product slots and purchase operations."""

from vending_machine.product import Product
from vending_machine.purchase_result import InsufficientFunds, OutOfStock, PurchaseResult, Success
from vending_machine.slot import Slot


class VendingMachine:
    """A vending machine that sells products from stocked slots.

    The machine is initialised with one slot per product, each starting
    with a quantity of 5.
    """

    STARTING_QUANTITY = 5

    def __init__(self) -> None:
        self._slots: dict[Product, Slot] = {
            product: Slot(product=product, quantity=self.STARTING_QUANTITY)
            for product in Product
        }

    def purchase(self, product: Product, balance: int) -> PurchaseResult:
        """Attempt to purchase *product* given *balance* cents inserted.

        Returns
        -------
        PurchaseResult
            ``Success`` on success, ``OutOfStock`` when the slot is empty,
            or ``InsufficientFunds`` when *balance* is below the product price.
        """
        slot = self._slots[product]

        if not slot.is_in_stock:
            return OutOfStock(product=product)

        if balance < product.price:
            return InsufficientFunds(product=product, inserted=balance)

        slot.decrement_quantity()
        change = balance - product.price
        return Success(product=product, change=change)
