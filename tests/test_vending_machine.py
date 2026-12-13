import pytest

from vending_machine import Product, VendingMachine


def test_vending_machine_creates_one_slot_per_product():
    vm = VendingMachine()
    assert len(vm.get_slots()) == len(Product)


def test_slots_match_product_order():
    vm = VendingMachine()
    slots = vm.get_slots()
    for idx, product in enumerate(Product):
        assert slots[idx].product is product


def test_default_initial_quantity():
    vm = VendingMachine()
    for slot in vm.get_slots():
        assert slot.quantity == 10


def test_custom_initial_quantity():
    vm = VendingMachine(initial_quantity=5)
    for slot in vm.get_slots():
        assert slot.quantity == 5


def test_get_slots_returns_defensive_copy():
    vm = VendingMachine()
    slots = vm.get_slots()
    slots.pop()
    assert len(vm.get_slots()) == len(Product)


def test_get_slots_returns_same_slot_objects():
    vm = VendingMachine()
    first_slots = vm.get_slots()
    second_slots = vm.get_slots()
    for s1, s2 in zip(first_slots, second_slots):
        assert s1 is s2
