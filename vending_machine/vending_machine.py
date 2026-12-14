"""Vending machine implementation.

Provides the ``VendingMachine`` class with a ``purchase`` method that
accepts a ``Product`` and returns a ``PurchaseResult`` variant.
"""

from vending_machine.product import Product
from vending_machine.purchase_result import InsufficientFunds, OutOfStock, PurchaseResult, Success


class VendingMachine:
    """A simple vending machine that can vend products."""

    def purchase(self, product: Product) -> PurchaseResult:
        """Attempt to vend *product*.

        Returns one of:

        - ``Success`` — the product was vended successfully.
        - ``InsufficientFunds`` — not enough money was inserted.
        - ``OutOfStock`` — the product is out of stock.
        """
        # Deterministic rule for demonstration:
        #   WATER  -> Success
        #   CHIPS  -> OutOfStock
        #   everything else -> InsufficientFunds
        if product is Product.CHIPS:
            return OutOfStock(product=product)
        if product is Product.WATER:
            return Success(product=product, change=0)
        return InsufficientFunds(product=product, inserted=0)
