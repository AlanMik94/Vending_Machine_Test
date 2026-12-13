import unittest

from vending_machine.vending_machine import VendingMachine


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


if __name__ == "__main__":
    unittest.main()
