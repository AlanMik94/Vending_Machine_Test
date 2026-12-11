"""Product model for the vending machine."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """An immutable product sold by the vending machine.

    The price is stored in integer cents to avoid floating-point errors.
    """

    name: str
    price: int
