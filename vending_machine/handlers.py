"""Handlers for vending machine menu options."""

from vending_machine.vending_machine import VendingMachine, format_cents
from vending_machine.product import Product
from vending_machine.purchase_result import (
    Success,
    InsufficientFunds,
    OutOfStock,
    PurchaseResult,
)

_MAX_INSERT_CENTS = 100_000  # $1,000


def handle_insert_money(machine: VendingMachine, user_input: str) -> str | None:
    """Insert money into the vending machine.

    Args:
        machine: The vending machine to update.
        user_input: String representation of the amount to insert.

    Returns:
        ``None`` on success (with the side effect of updating
        ``machine.balance``), or an error message string on failure.
    """
    stripped = user_input.strip()

    try:
        amount = int(stripped)
    except ValueError:
        return "Please enter a valid number."

    if amount <= 0:
        return "Please enter a positive amount."

    if amount > _MAX_INSERT_CENTS:
        return f"Maximum insert amount is {_MAX_INSERT_CENTS} cents."

    machine.insert_money(amount)
    return None


def handle_check_balance(machine: VendingMachine) -> str:
    """Return a formatted string showing the current balance.

    Args:
        machine: The vending machine to query.

    Returns:
        A string like ``"Balance: $1.25"``.
    """
    return f"Balance: {format_cents(machine.balance)}"


def handle_purchase(machine: VendingMachine, product: Product) -> PurchaseResult:
    """Attempt a purchase and print the result message.

    Args:
        machine: The vending machine to process.
        product: The product to purchase.

    Returns:
        The ``PurchaseResult`` from ``machine.purchase``.
    """
    result = machine.purchase(product)

    if isinstance(result, Success):
        print(f"Vended {product.display_name}")
        print(f"Change: {format_cents(result.change)}")
    elif isinstance(result, InsufficientFunds):
        print(f"Not enough money for {product.display_name}")
        print(f"Shortfall: {format_cents(result.shortfall)}")
    elif isinstance(result, OutOfStock):
        print(f"{product.display_name} is out of stock.")

    return result
