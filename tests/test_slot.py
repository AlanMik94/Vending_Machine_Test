import pytest

from vending_machine import Product, Slot


@pytest.fixture
def product() -> Product:
    return Product(name="Cola", price=150)


def test_slot_holds_product_reference_and_quantity(product):
    slot = Slot(product=product, quantity=5)

    assert slot.product is product
    assert slot.quantity == 5


def test_negative_starting_quantity_raises(product):
    with pytest.raises(ValueError):
        Slot(product=product, quantity=-1)


def test_is_in_stock_when_quantity_positive(product):
    assert Slot(product=product, quantity=1).is_in_stock is True


def test_is_not_in_stock_when_quantity_zero(product):
    assert Slot(product=product, quantity=0).is_in_stock is False


def test_decrement_quantity_lowers_quantity_by_one(product):
    slot = Slot(product=product, quantity=3)

    slot.decrement_quantity()

    assert slot.quantity == 2


def test_decrement_last_item_makes_slot_out_of_stock(product):
    slot = Slot(product=product, quantity=1)

    slot.decrement_quantity()

    assert slot.quantity == 0
    assert slot.is_in_stock is False


def test_decrement_at_zero_raises_and_keeps_quantity_zero(product):
    slot = Slot(product=product, quantity=0)

    with pytest.raises(ValueError):
        slot.decrement_quantity()

    assert slot.quantity == 0
