"""Menu handler for purchase operations.

Provides ``handle_purchase`` which delegates to a ``VendingMachine`` and
branches on the ``PurchaseResult`` variant using a ``match`` statement.
"""

from vending_machine.money import format_cents
from vending_machine.product import Product
from vending_machine.purchase_result import (
    InsufficientFunds,
    OutOfStock,
    PurchaseResult,
    Success,
)
from vending_machine.vending_machine import VendingMachine


def handle_purchase(machine: VendingMachine, product: Product) -> PurchaseResult:
    """Handle a purchase by delegating to *machine* and branching on the result.

    Each ``PurchaseResult`` variant is handled in its own block with a
    descriptive message printed to stdout.
    """
    result = machine.purchase(product)

    match result:
        case Success(product=success_product, change=change):
            print(f"Vended {success_product.display_name}. Change: ${format_cents(change)}")
        case InsufficientFunds(product=insuff_product, inserted=inserted):
            print(
                f"Not enough money for {insuff_product.display_name}. "
                f"Inserted: ${format_cents(inserted)}, Shortfall: ${format_cents(result.shortfall)}"
            )
        case OutOfStock(product=out_of_stock_product):
            print(f"{out_of_stock_product.display_name} is out of stock.")

    return result
