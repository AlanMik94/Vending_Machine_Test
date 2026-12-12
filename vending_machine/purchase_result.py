"""Outcome of a purchase attempt.

This is the Python version of a "sealed interface with record variants":
``PurchaseResult`` is an abstract base that cannot be instantiated directly
and cannot be subclassed outside this module. Its only variants are the
immutable dataclasses ``Success``, ``InsufficientFunds`` and ``OutOfStock``.

All amounts are expressed as whole cents (``int``), never as floats.
"""

from dataclasses import dataclass

from vending_machine.product import Product


class PurchaseResult:
    """Base type for the result of a purchase attempt.

    Use ``isinstance`` checks against the variants ``Success``,
    ``InsufficientFunds`` and ``OutOfStock`` to handle each outcome.
    """

    def __new__(cls, *args, **kwargs):
        """Prevent direct instantiation of the base type.

        Raises:
            TypeError: If ``PurchaseResult`` itself is instantiated.
        """
        if cls is PurchaseResult:
            raise TypeError(
                "PurchaseResult cannot be instantiated directly; "
                "use Success, InsufficientFunds or OutOfStock"
            )
        return super().__new__(cls)

    def __init_subclass__(cls, **kwargs) -> None:
        """Seal the type so only variants in this module may subclass it.

        Raises:
            TypeError: If a subclass is defined outside this module.
        """
        super().__init_subclass__(**kwargs)
        if cls.__module__ != __name__:
            raise TypeError(
                "PurchaseResult is sealed; cannot subclass it outside "
                f"{__name__}"
            )


@dataclass(frozen=True)
class Success(PurchaseResult):
    """The purchase succeeded; ``change`` (in cents) is returned."""

    product: Product
    change: int

    def __post_init__(self) -> None:
        """Validate that the change is not negative."""
        if self.change < 0:
            raise ValueError("change cannot be negative")


@dataclass(frozen=True)
class InsufficientFunds(PurchaseResult):
    """Not enough money was inserted to buy ``product``.

    ``inserted`` is the amount inserted so far, in cents.
    """

    product: Product
    inserted: int

    def __post_init__(self) -> None:
        """Validate that ``inserted`` is non-negative and below the price."""
        if not 0 <= self.inserted < self.product.price:
            raise ValueError(
                "inserted must be at least 0 and less than the product price"
            )

    @property
    def shortfall(self) -> int:
        """Amount in cents still needed to buy the product."""
        return self.product.price - self.inserted


@dataclass(frozen=True)
class OutOfStock(PurchaseResult):
    """The requested ``product`` is out of stock."""

    product: Product
