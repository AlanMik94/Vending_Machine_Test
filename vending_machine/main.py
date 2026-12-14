"""Application entry point and menu handler for the vending machine."""

import sys
from typing import Optional

from vending_machine.display import display_products
from vending_machine.menu_option import MenuOption
from vending_machine.product import Product
from vending_machine.slot import Slot
from vending_machine.vending_machine import VendingMachine, format_cents
from vending_machine import handlers


class VendingMachineApp:
    """Top-level application that manages the vending machine menu loop."""

    def __init__(self, input_reader: Optional[object] = None) -> None:
        """Initialise the application.

        Args:
            input_reader: A readable input source (defaults to ``sys.stdin``).
        """
        self._input_reader = input_reader if input_reader is not None else sys.stdin
        self._machine = VendingMachine()
        # Stock one Slot per Product with default quantity 5
        for product in Product:
            self._machine.add_slot(Slot(product=product, quantity=5))

    @property
    def balance(self) -> int:
        """Current inserted money in cents."""
        return self._machine.balance

    def handle_cancel(self) -> int:
        """Return the remaining balance as change and reset it to zero.

        Returns:
            The current balance in cents.
        """
        return self._machine.collect_change()

    def run(self) -> None:
        """Run the main menu loop until the user selects EXIT.

        Dispatches on ``MenuOption`` values and prints results.
        On EXIT, cleans up the input reader and exits.
        """
        while True:
            choice = self._get_choice()
            if choice is None:
                break

            menu_option = MenuOption.from_number(choice)

            if menu_option == MenuOption.EXIT:
                self._cleanup()
                return
            elif menu_option == MenuOption.CANCEL:
                change = self.handle_cancel()
                print(f"Change returned: {format_cents(change)}")
            elif menu_option == MenuOption.DISPLAY_PRODUCTS:
                print(display_products(self._machine.slots))
            elif menu_option == MenuOption.INSERT_MONEY:
                amount_str = self._read_line("Enter amount to insert: ")
                if amount_str is None:
                    break
                error = handlers.handle_insert_money(self._machine, amount_str)
                if error is not None:
                    print(error)
            elif menu_option == MenuOption.SELECT_PRODUCT:
                product_num_str = self._read_line("Enter product number: ")
                if product_num_str is None:
                    break
                try:
                    product_num = int(product_num_str)
                    if product_num < 1 or product_num > 7:
                        raise ValueError
                except ValueError:
                    print("Error: invalid product number")
                    continue
                product = list(Product)[product_num - 1]
                handlers.handle_purchase(self._machine, product)
            elif menu_option == MenuOption.CHECK_BALANCE:
                print(handlers.handle_check_balance(self._machine))

    def _show_menu(self) -> None:
        """Print the menu options."""
        for option in MenuOption:
            print(f"{option.number}) {option.description}")

    def _read_line(self, prompt: str) -> Optional[str]:
        """Print *prompt* and read one line from the input reader.

        Returns ``None`` on EOF.
        """
        print(prompt, end="")
        raw = self._input_reader.readline()
        if not raw:
            return None
        return raw.strip()

    def _get_choice(self) -> Optional[int]:
        """Read a choice from the input reader.

        Returns:
            The integer choice, or None if EOF / error.
        """
        while True:
            self._show_menu()
            raw = self._input_reader.readline()
            if not raw:  # EOF — readline returns empty string
                return None
            raw = raw.strip()
            try:
                choice = int(raw)
            except ValueError:
                print("Error: invalid input")
                continue
            try:
                MenuOption.from_number(choice)
            except ValueError:
                print("Error: invalid input")
                continue
            return choice

    def _cleanup(self) -> None:
        """Clean up resources (e.g. close the input reader)."""
        # sys.stdin does not need closing, but if a custom reader was
        # provided and has a close method, call it.
        if hasattr(self._input_reader, "close"):
            self._input_reader.close()


def main() -> None:
    """Entry point: create the app and run it."""
    app = VendingMachineApp()
    app.run()
