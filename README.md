# Vending Machine

A console-based vending machine simulation built in Python.

## Requirements

- Python >= 3.10

## Installation

It is recommended to use a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

The `[dev]` extra installs `pytest` for running tests.

## Running

```bash
python -m vending_machine
```

This starts the interactive menu loop with the following options:

1. Display products
2. Insert money
3. Select product
4. Cancel and return money
5. Check balance
0. Exit

## Testing

Run all tests:

```bash
pytest
```

Run a single test file:

```bash
pytest tests/test_display_products.py
```

## Package Layout

```
vending_machine/
├── __init__.py          # Package exports
├── __main__.py          # Entry point for `python -m vending_machine`
├── display.py           # Display utilities (product table)
├── handlers.py          # Menu option handlers (purchase, balance, insert money)
├── main.py              # Application class and run loop
├── menu_option.py       # MenuOption enum
├── money.py             # Currency formatting
├── product.py           # Product enum
├── purchase_result.py   # Purchase result types
├── slot.py              # Product slot management
└── vending_machine.py   # Core VendingMachine class
tests/
├── test_display_products.py
├── test_e2e.py
├── test_handlers.py
├── test_main.py
├── test_menu_option.py
├── test_money.py
├── test_product.py
├── test_purchase_result.py
├── test_slot.py
└── test_vending_machine.py
```
