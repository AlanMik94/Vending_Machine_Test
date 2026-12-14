"""Money formatting utilities."""


def format_cents(cents: int) -> str:
    """Format an integer number of cents as a dollar string.

    Uses ``divmod`` and integer formatting — no floats, no ``¢``.

    Args:
        cents: Non-negative integer amount in cents.

    Returns:
        A string like ``"1.25"`` (no dollar sign prefix).
    """
    dollars, cents_part = divmod(cents, 100)
    return f"{dollars}.{cents_part:02d}"
