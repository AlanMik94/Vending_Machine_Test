"""Vending machine console application entry point."""

from vending_machine.main import main as run_app


def main_entry() -> None:
    """Run the vending machine console application."""
    run_app()


if __name__ == "__main__":
    main_entry()
