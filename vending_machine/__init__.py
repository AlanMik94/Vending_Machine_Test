"""Vending machine package."""

from vending_machine.product import Product
from vending_machine.purchase_result import (
    InsufficientFunds,
    OutOfStock,
    PurchaseResult,
    Success,
)
from vending_machine.slot import Slot

__all__ = [
    "InsufficientFunds",
    "OutOfStock",
    "Product",
    "PurchaseResult",
    "Slot",
    "Success",
]
