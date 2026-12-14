import unittest

from vending_machine.vending_machine import VendingMachine
from vending_machine.slot import Slot
from vending_machine.product import Product
from vending_machine.purchase_result import OutOfStock, InsufficientFunds, Success


class VendingMachineTest(unittest.TestCase):
    def test_initial_balance_is_zero(self):
        vm = VendingMachine()
        self.assertEqual(vm.balance, 0)

    def test_insert_money_increases_balance(self):
        vm = VendingMachine()
        vm.insert_money(100)
        self.assertEqual(vm.balance, 100)
        vm.insert_money(50)
        self.assertEqual(vm.balance, 150)

    def test_insert_money_zero_is_noop(self):
        vm = VendingMachine()
        vm.insert_money(100)
        vm.insert_money(0)
        self.assertEqual(vm.balance, 100)

    def test_insert_money_negative_raises_value_error(self):
        vm = VendingMachine()
        with self.assertRaises(ValueError):
            vm.insert_money(-1)

    def test_balance_returns_current_amount(self):
        vm = VendingMachine()
        vm.insert_money(200)
        self.assertEqual(vm.balance, 200)

    def test_collect_change_returns_balance_and_resets(self):
        vm = VendingMachine()
        vm.insert_money(75)
        returned = vm.collect_change()
        self.assertEqual(returned, 75)
        self.assertEqual(vm.balance, 0)

    def test_collect_change_after_reset_returns_zero(self):
        vm = VendingMachine()
        vm.insert_money(50)
        vm.collect_change()
        returned = vm.collect_change()
        self.assertEqual(returned, 0)

    def test_purchase_out_of_stock_no_slot(self):
        vm = VendingMachine()
        result = vm.purchase(Product.COLA)
        self.assertIsInstance(result, OutOfStock)
        self.assertEqual(result.product, Product.COLA)

    def test_purchase_out_of_stock_empty_slot(self):
        vm = VendingMachine()
        vm.add_slot(Slot(Product.COLA, 0))
        result = vm.purchase(Product.COLA)
        self.assertIsInstance(result, OutOfStock)

    def test_purchase_insufficient_funds(self):
        vm = VendingMachine()
        vm.add_slot(Slot(Product.COLA, 5))
        vm.insert_money(100)  # COLA costs 125
        result = vm.purchase(Product.COLA)
        self.assertIsInstance(result, InsufficientFunds)
        self.assertEqual(result.shortfall, 25)
        self.assertEqual(result.product, Product.COLA)
        self.assertEqual(result.inserted, 100)
        # Balance should be unchanged
        self.assertEqual(vm.balance, 100)

    def test_purchase_success(self):
        vm = VendingMachine()
        vm.add_slot(Slot(Product.COLA, 5))
        vm.insert_money(200)  # COLA costs 125
        result = vm.purchase(Product.COLA)
        self.assertIsInstance(result, Success)
        self.assertEqual(result.product, Product.COLA)
        self.assertEqual(result.change, 200)
        # Balance should be reset to 0
        self.assertEqual(vm.balance, 0)

    def test_purchase_decrements_stock(self):
        vm = VendingMachine()
        slot = Slot(Product.COLA, 3)
        vm.add_slot(slot)
        vm.insert_money(200)
        vm.purchase(Product.COLA)
        self.assertEqual(slot.quantity, 2)


if __name__ == "__main__":
    unittest.main()
