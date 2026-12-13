"""Tests for the VendingMachine.purchase method."""

import pytest

from vending_machine import (
    InsufficientFunds,
    OutOfStock,
    Product,
    PurchaseResult,
    Success,
    VendingMachine,
)


@pytest.fixture
def vm() -> VendingMachine:
    """A vending machine with default stock (5 per product)."""
    return VendingMachine()


def test_purchase_succeeds_with_sufficient_balance(vm):
    """When balance >= price and product is in stock, purchase returns Success."""
    result = vm.purchase(Product.COLA, 200)  # COLA costs 125

    assert isinstance(result, Success)
    assert result.product is Product.COLA
    assert result.change == 75  # 200 - 125


def test_purchase_succeeds_exact_balance(vm):
    """When balance == price, change should be 0."""
    result = vm.purchase(Product.COLA, 125)

    assert isinstance(result, Success)
    assert result.change == 0


def test_purchase_decrements_stock_on_success(vm):
    """A successful purchase should reduce the slot quantity by 1."""
    initial = vm._slots[Product.COLA].quantity
    vm.purchase(Product.COLA, 200)
    assert vm._slots[Product.COLA].quantity == initial - 1


def test_purchase_returns_out_of_stock_when_quantity_zero(vm):
    """When the slot is empty, purchase should return OutOfStock."""
    # Deplete the slot
    for _ in range(5):
        vm.purchase(Product.COLA, 200)

    result = vm.purchase(Product.COLA, 200)

    assert isinstance(result, OutOfStock)
    assert result.product is Product.COLA
    # Stock should remain 0 (not decremented further)
    assert vm._slots[Product.COLA].quantity == 0


def test_purchase_returns_insufficient_funds_when_balance_too_low(vm):
    """When balance < price, purchase should return InsufficientFunds."""
    result = vm.purchase(Product.COLA, 100)  # COLA costs 125

    assert isinstance(result, InsufficientFunds)
    assert result.product is Product.COLA
    assert result.inserted == 100
    assert result.shortfall == 25  # 125 - 100


def test_purchase_does_not_decrement_stock_on_insufficient_funds(vm):
    """An insufficient-funds result should NOT reduce stock."""
    initial = vm._slots[Product.COLA].quantity
    vm.purchase(Product.COLA, 100)  # COLA costs 125
    assert vm._slots[Product.COLA].quantity == initial


def test_purchase_does_not_decrement_stock_on_out_of_stock(vm):
    """An out-of-stock result should NOT reduce stock."""
    for _ in range(5):
        vm.purchase(Product.COLA, 200)
    initial = vm._slots[Product.COLA].quantity
    vm.purchase(Product.COLA, 200)
    assert vm._slots[Product.COLA].quantity == initial
