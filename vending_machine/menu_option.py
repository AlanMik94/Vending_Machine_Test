"""Menu options offered by the vending machine's text interface."""

from enum import Enum

from vending_machine.money import format_cents
from vending_machine.product import Product
from vending_machine.slot import Slot


class MenuOption(Enum):
    """An option in the vending machine's main menu.

    Each member's value is a ``(number, description)`` tuple, where
    ``number`` is what the user types to choose the option and
    ``description`` is the text shown in the menu.
    """

    DISPLAY_PRODUCTS = (1, "Display products")
    INSERT_MONEY = (2, "Insert money")
    SELECT_PRODUCT = (3, "Select product")
    CANCEL = (4, "Cancel and return money")
    CHECK_BALANCE = (5, "Check balance")
    EXIT = (0, "Exit")

    @property
    def number(self) -> int:
        """Number the user enters to choose this option."""
        return self.value[0]

    @property
    def description(self) -> str:
        """Human-readable description shown in the menu."""
        return self.value[1]

    @classmethod
    def from_number(cls, number: int) -> "MenuOption":
        """Look up a menu option by its number.

        Args:
            number: The number the user entered.

        Returns:
            The menu option with the given number.

        Raises:
            ValueError: If no menu option has the given number.
        """
        for option in cls:
            if option.number == number:
                return option
        raise ValueError(f"No menu option with number {number}")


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
    col_num = max(col_num, 4)  # minimum width for "Num"
    col_name = max(len(p.display_name) for p in products)
    col_name = max(col_name, 4)  # minimum width for "Name"
    col_price = 8  # "$X.XX" = 5 chars + padding
    col_stock = max(len("In Stock"), len("Out of Stock"))
    col_stock = max(col_stock, 8)  # minimum width for "Stock"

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
