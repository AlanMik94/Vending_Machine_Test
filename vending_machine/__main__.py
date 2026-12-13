"""Vending machine console application entry point."""

from vending_machine.menu_option import MenuOption


WELCOME_BANNER = """
========================================
       Welcome to the Vending Machine
========================================
"""


def main() -> None:
    """Run the vending machine console application."""
    print(WELCOME_BANNER)

    while True:
        for option in MenuOption:
            print(f"  {option.number}) {option.description}")

        user_input = input("\nEnter your choice: ")

        try:
            selected = MenuOption.from_number(int(user_input))
        except (ValueError, TypeError):
            print(f"Invalid input: {user_input!r}. Please enter a number.")
            continue

        if selected is MenuOption.EXIT:
            print("Thank you for using the Vending Machine. Goodbye!")
            break

        # TODO: dispatch to the appropriate use case handler
        print(f"You selected: {selected.description}")


if __name__ == "__main__":
    main()
