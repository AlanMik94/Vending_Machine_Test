import pytest
from vending_machine.handlers import handle_insert_money, handle_check_balance
from vending_machine.vending_machine import VendingMachine
from vending_machine.slot import Slot
from vending_machine.product import Product
from vending_machine.purchase_result import Success, InsufficientFunds, OutOfStock
from vending_machine.handlers import handle_purchase


class TestHandleInsertMoney:
    """Tests for handle_insert_money."""

    def test_valid_positive_insert(self):
        machine = VendingMachine()
        result = handle_insert_money(machine, "100")
        assert result is None
        assert machine.balance == 100

    def test_multiple_inserts_accumulate(self):
        machine = VendingMachine()
        handle_insert_money(machine, "50")
        handle_insert_money(machine, "50")
        assert machine.balance == 100

    def test_non_numeric_input(self):
        machine = VendingMachine()
        result = handle_insert_money(machine, "abc")
        assert result == "Please enter a valid number."
        assert machine.balance == 0

    def test_zero_input(self):
        machine = VendingMachine()
        result = handle_insert_money(machine, "0")
        assert result == "Please enter a positive amount."
        assert machine.balance == 0

    def test_negative_input(self):
        machine = VendingMachine()
        result = handle_insert_money(machine, "-5")
        assert result == "Please enter a positive amount."
        assert machine.balance == 0

    def test_excessively_large_input(self):
        machine = VendingMachine()
        result = handle_insert_money(machine, "200000")
        assert result == "Maximum insert amount is 100000 cents."
        assert machine.balance == 0

    def test_whitespace_handling(self):
        machine = VendingMachine()
        result = handle_insert_money(machine, "  50  ")
        assert result is None
        assert machine.balance == 50


class TestHandleCheckBalance:
    """Tests for handle_check_balance."""

    def test_zero_balance(self):
        machine = VendingMachine()
        assert handle_check_balance(machine) == "Balance: $0.00"

    def test_dollar_amount(self):
        machine = VendingMachine()
        machine.insert_money(125)
        assert handle_check_balance(machine) == "Balance: $1.25"

    def test_round_dollars(self):
        machine = VendingMachine()
        machine.insert_money(200)
        assert handle_check_balance(machine) == "Balance: $2.00"

    def test_large_balance(self):
        machine = VendingMachine()
        machine.insert_money(100000)
        assert handle_check_balance(machine) == "Balance: $1000.00"


class TestHandlePurchase:
    """Tests for handle_purchase."""

    def test_handle_purchase_success(self, capfd):
        machine = VendingMachine()
        machine.add_slot(Slot(Product.CHIPS, 5))
        machine.insert_money(150)
        result = handle_purchase(machine, Product.CHIPS)
        assert isinstance(result, Success)
        assert result.product == Product.CHIPS
        assert result.change == 150
        captured = capfd.readouterr()
        assert "Vended Chips" in captured.out
        assert "Change: $1.50" in captured.out

    def test_handle_purchase_insufficient_funds(self, capfd):
        machine = VendingMachine()
        machine.add_slot(Slot(Product.COLA, 5))
        machine.insert_money(100)
        result = handle_purchase(machine, Product.COLA)
        assert isinstance(result, InsufficientFunds)
        assert result.shortfall == 25
        captured = capfd.readouterr()
        assert "Not enough money for Cola" in captured.out
        assert "Shortfall: $0.25" in captured.out

    def test_handle_purchase_out_of_stock(self, capfd):
        machine = VendingMachine()
        machine.add_slot(Slot(Product.GUM, 0))
        result = handle_purchase(machine, Product.GUM)
        assert isinstance(result, OutOfStock)
        captured = capfd.readouterr()
        assert "Gum is out of stock." in captured.out

    def test_handle_purchase_no_slot(self, capfd):
        machine = VendingMachine()
        result = handle_purchase(machine, Product.COLA)
        assert isinstance(result, OutOfStock)
        captured = capfd.readouterr()
        assert "Cola is out of stock." in captured.out
