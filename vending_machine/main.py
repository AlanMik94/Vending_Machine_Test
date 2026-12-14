"""Application entry point and menu handler for the vending machine."""

import sys
from typing import Optional

from vending_machine.menu_option import MenuOption
from vending_machine.vending_machine import VendingMachine


class VendingMachineApp:
    """Top-level application that manages the vending machine menu loop."""

    def __init__(self, input_reader: Optional[object] = None) -> None:
        """Initialise the application.

        Args:
            input_reader: A readable input source (defaults to ``sys.stdin``).
        """
        self._input_reader = input_reader if input_reader is not None else sys.stdin
        self._balance: int = 0
        self._machine = VendingMachine()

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
                print(f"Change returned: {change}")
            elif menu_option == MenuOption.DISPLAY_PRODUCTS:
                print("Display products (not yet implemented)")
            elif menu_option == MenuOption.INSERT_MONEY:
                print("Insert money (not yet implemented)")
            elif menu_option == MenuOption.SELECT_PRODUCT:
                print("Select product (not yet implemented)")

    def _show_menu(self) -> None:
        """Print the menu options."""
        for option in MenuOption:
            print(f"{option.number}) {option.description}")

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
