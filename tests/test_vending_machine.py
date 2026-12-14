"""Tests for VendingMachine and handle_purchase."""

import pytest

from vending_machine.product import Product
from vending_machine.purchase_result import InsufficientFunds, OutOfStock, Success
from vending_machine.vending_machine import VendingMachine
from vending_machine.menu_handler import handle_purchase


class TestVendingMachinePurchase:
    """Tests for VendingMachine.purchase return paths."""

    @pytest.fixture
    def machine(self):
        return VendingMachine()

    def test_water_returns_success(self, machine):
        result = machine.purchase(Product.WATER)
        assert isinstance(result, Success)
        assert result.product is Product.WATER
        assert result.change == 0

    def test_chips_returns_out_of_stock(self, machine):
        result = machine.purchase(Product.CHIPS)
        assert isinstance(result, OutOfStock)
        assert result.product is Product.CHIPS

    def test_other_product_returns_insufficient_funds(self, machine):
        result = machine.purchase(Product.COLA)
        assert isinstance(result, InsufficientFunds)
        assert result.product is Product.COLA
        assert result.inserted == 0


class TestHandlePurchase:
    """Tests for handle_purchase branching on PurchaseResult variants."""

    def test_water_prints_success_message(self, capfd):
        machine = VendingMachine()
        result = handle_purchase(machine, Product.WATER)

        assert isinstance(result, Success)

        captured = capfd.readouterr()
        assert "Vended Water" in captured.out
        assert "Change: 0¢" in captured.out

    def test_chips_prints_out_of_stock_message(self, capfd):
        machine = VendingMachine()
        result = handle_purchase(machine, Product.CHIPS)

        assert isinstance(result, OutOfStock)

        captured = capfd.readouterr()
        assert "Chips is out of stock." in captured.out

    def test_cola_prints_shortfall_message(self, capfd):
        machine = VendingMachine()
        result = handle_purchase(machine, Product.COLA)

        assert isinstance(result, InsufficientFunds)

        captured = capfd.readouterr()
        assert "Not enough money for Cola" in captured.out
        assert "Inserted: 0¢" in captured.out
        assert "Shortfall: 125¢" in captured.out
