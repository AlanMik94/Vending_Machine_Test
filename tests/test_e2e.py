"""End-to-end tests for VendingMachineApp."""

import io
import unittest
from contextlib import redirect_stdout

from vending_machine.main import VendingMachineApp


def _run_app(input_text: str):
    """Run the app with the given input text and return captured stdout."""
    reader = io.StringIO(input_text)
    app = VendingMachineApp(input_reader=reader)
    f = io.StringIO()
    with redirect_stdout(f):
        app.run()
    return f.getvalue()


class TestE2EInsertAndPurchase(unittest.TestCase):
    """Acceptance test: insert money then purchase product 1 (Cola)."""

    def test_purchase_cola(self):
        """Input: 2 (insert) 200 (amount) 3 (select) 1 (Cola) 0 (exit).

        Cola costs $1.25 (125 cents). Inserting 200 cents gives change of
        $0.75 (200 - 125 = 75 cents).
        """
        output = _run_app("2\n200\n3\n1\n0\n")
        self.assertIn("Vended Cola", output)
        self.assertIn("$0.75", output)


class TestE2EInvalidProductNumber(unittest.TestCase):
    """Invalid product number should print error, balance unchanged."""

    def test_out_of_range(self):
        reader = io.StringIO("2\n200\n3\n99\n0\n")
        app = VendingMachineApp(input_reader=reader)
        f = io.StringIO()
        with redirect_stdout(f):
            app.run()
        self.assertIn("Error: invalid product number", f.getvalue())
        # Balance should still be 200 (no purchase happened)
        self.assertEqual(app.balance, 200)

    def test_non_numeric(self):
        output = _run_app("2\n200\n3\nabc\n0\n")
        self.assertIn("Error: invalid product number", output)


class TestE2EInsufficientFunds(unittest.TestCase):
    """Insufficient funds should print error message."""

    def test_insufficient_funds(self):
        """Cola is $1.25 (125 cents); insert only 50."""
        output = _run_app("2\n50\n3\n1\n0\n")
        self.assertIn("Not enough money for Cola", output)


class TestE2ECheckBalance(unittest.TestCase):
    """Check balance after inserting money."""

    def test_check_balance(self):
        output = _run_app("2\n300\n5\n0\n")
        self.assertIn("Balance: $3.00", output)


class TestE2ECancelReturnsChange(unittest.TestCase):
    """Cancel should return change and reset balance to 0."""

    def test_cancel_returns_change(self):
        output = _run_app("2\n500\n4\n0\n")
        self.assertIn("Change returned: $5.00", output)


class TestE2EDisplayProducts(unittest.TestCase):
    """Display products should list all products."""

    def test_display_products(self):
        output = _run_app("1\n0\n")
        self.assertIn("Cola", output)
        self.assertIn("Diet Cola", output)
        self.assertIn("Water", output)
        self.assertIn("Orange Juice", output)
        self.assertIn("Chips", output)
        self.assertIn("Candy Bar", output)
        self.assertIn("Gum", output)


class TestE2EEofMidPrompt(unittest.TestCase):
    """EOF during a secondary prompt should exit cleanly."""

    def test_eof_during_insert_prompt(self):
        """EOF right after menu is shown during INSERT_MONEY."""
        reader = io.StringIO("2\n")  # SELECT insert, then EOF on amount prompt
        app = VendingMachineApp(input_reader=reader)
        f = io.StringIO()
        with redirect_stdout(f):
            app.run()
        # Should not raise; just exit cleanly
        self.assertIn("Enter amount to insert:", f.getvalue())


if __name__ == "__main__":
    unittest.main()
