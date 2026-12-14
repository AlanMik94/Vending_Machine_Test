"""Vending machine balance management.

All prices and amounts are expressed as whole cents (``int``), never as floats.
"""


class VendingMachine:
    """A vending machine that manages inserted money as balance.

    The internal balance is stored as an ``int`` representing whole cents.
    """

    def __init__(self) -> None:
        """Initialize the vending machine with a balance of zero."""
        self._balance = 0

    @property
    def balance(self) -> int:
        """Current balance in whole cents."""
        return self._balance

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
