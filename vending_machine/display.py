"""Display utilities for the vending machine's text interface."""

from vending_machine.money import format_cents
from vending_machine.product import Product
from vending_machine.slot import Slot


def display_products(slots: dict[Product, Slot]) -> str:
    """Display all products as a formatted table.

    Args:
        slots: Mapping from each Product to its Slot.

    Returns:
        A formatted table string with columns for product number,
        name, price, and stock status, plus a header row.
    """
    products = list(Product)
    # Determine column widths
    col_num = max(len(str(i + 1)) for i in range(len(products)))
    col_num = max(col_num, 4)  # minimum width of 4 for the number column
    col_name = max(len(p.display_name) for p in products)
    col_name = max(col_name, 4)  # minimum width for "Name"
    col_price = 8  # fixed width that fits "$X.XX" plus the "Price" header with padding
    col_stock = max(len("In Stock"), len("Out of Stock"))
    col_stock = max(col_stock, 8)  # "Out of Stock" is 12 wide, so the min-8 guard never applies

    header = f"{'Num':>{col_num}}  {'Name':<{col_name}}  {'Price':>{col_price}}  {'Stock':<{col_stock}}"
    separator = f"{'':->{col_num}}--{'':->{col_name}}--{'':->{col_price}}--{'':->{col_stock}}"

    lines = [header, separator]
    for i, product in enumerate(products, start=1):
        slot = slots.get(product)
        if slot is None:
            stock_status = "Out of Stock"
        else:
            stock_status = "In Stock" if slot.is_in_stock else "Out of Stock"
        price_str = f"${format_cents(product.price)}"
        line = f"{i:>{col_num}}  {product.display_name:<{col_name}}  {price_str:>{col_price}}  {stock_status:<{col_stock}}"
        lines.append(line)

    return "\n".join(lines)
