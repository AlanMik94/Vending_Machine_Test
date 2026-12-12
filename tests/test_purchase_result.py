import dataclasses

import pytest

from vending_machine.product import Product
from vending_machine.purchase_result import (
    InsufficientFunds,
    OutOfStock,
    PurchaseResult,
    Success,
)


def describe(result):
    if isinstance(result, Success):
        return "success"
    if isinstance(result, InsufficientFunds):
        return "insufficient"
    if isinstance(result, OutOfStock):
        return "out_of_stock"
    raise AssertionError(f"unknown result: {result!r}")


@pytest.mark.parametrize(
    "result",
    [
        Success(Product.COLA, 0),
        InsufficientFunds(Product.COLA, 100),
        OutOfStock(Product.GUM),
    ],
)
def test_variants_are_purchase_results(result):
    assert isinstance(result, PurchaseResult)


def test_describe_success():
    assert describe(Success(Product.WATER, 25)) == "success"


def test_describe_insufficient_funds():
    assert describe(InsufficientFunds(Product.WATER, 50)) == "insufficient"


def test_describe_out_of_stock():
    assert describe(OutOfStock(Product.WATER)) == "out_of_stock"


def test_success_is_frozen():
    result = Success(Product.COLA, 0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        result.change = 10


def test_insufficient_funds_is_frozen():
    result = InsufficientFunds(Product.COLA, 100)
    with pytest.raises(dataclasses.FrozenInstanceError):
        result.inserted = 0


def test_out_of_stock_is_frozen():
    result = OutOfStock(Product.COLA)
    with pytest.raises(dataclasses.FrozenInstanceError):
        result.product = Product.GUM


def test_equal_values_are_equal():
    assert Success(Product.COLA, 25) == Success(Product.COLA, 25)
    assert InsufficientFunds(Product.COLA, 100) == InsufficientFunds(
        Product.COLA, 100
    )
    assert OutOfStock(Product.GUM) == OutOfStock(Product.GUM)


def test_different_values_are_not_equal():
    assert Success(Product.COLA, 25) != Success(Product.COLA, 0)
    assert OutOfStock(Product.GUM) != OutOfStock(Product.COLA)


def test_different_variants_are_not_equal():
    assert OutOfStock(Product.GUM) != Success(Product.GUM, 0)
    assert Success(Product.GUM, 0) != InsufficientFunds(Product.GUM, 0)
    assert InsufficientFunds(Product.GUM, 0) != OutOfStock(Product.GUM)


def test_success_rejects_negative_change():
    with pytest.raises(ValueError):
        Success(Product.COLA, -1)


def test_insufficient_funds_rejects_negative_inserted():
    with pytest.raises(ValueError):
        InsufficientFunds(Product.COLA, -1)


def test_insufficient_funds_rejects_inserted_equal_to_price():
    with pytest.raises(ValueError):
        InsufficientFunds(Product.COLA, Product.COLA.price)


def test_insufficient_funds_rejects_inserted_above_price():
    with pytest.raises(ValueError):
        InsufficientFunds(Product.COLA, Product.COLA.price + 1)


def test_shortfall():
    assert InsufficientFunds(Product.COLA, 100).shortfall == 25
    assert InsufficientFunds(Product.GUM, 0).shortfall == 50


def test_purchase_result_cannot_be_instantiated():
    with pytest.raises(TypeError):
        PurchaseResult()


def test_purchase_result_cannot_be_subclassed_outside_module():
    with pytest.raises(TypeError):

        class Foo(PurchaseResult):
            pass
