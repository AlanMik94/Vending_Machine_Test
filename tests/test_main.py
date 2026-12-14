"""Tests for vending_machine.main."""

import io
import unittest
from unittest.mock import patch

from vending_machine.main import VendingMachineApp, main


class TestHandleCancel(unittest.TestCase):
    def test_returns_balance_and_resets_to_zero(self):
        reader = io.StringIO()
        app = VendingMachineApp(input_reader=reader)
        app._machine.insert_money(500)
        change = app.handle_cancel()
        self.assertEqual(change, 500)
        self.assertEqual(app.balance, 0)

    def test_returns_zero_when_balance_is_zero(self):
        reader = io.StringIO()
        app = VendingMachineApp(input_reader=reader)
        change = app.handle_cancel()
        self.assertEqual(change, 0)
        self.assertEqual(app.balance, 0)


class TestRunExitFlow(unittest.TestCase):
    def test_cleanup_called_on_exit(self):
        reader = io.StringIO()
        app = VendingMachineApp(input_reader=reader)
        with patch.object(reader, 'close') as mock_close:
            with patch.object(app, '_show_menu'):
                with patch.object(app, '_get_choice', return_value=0):
                    app.run()
            mock_close.assert_called_once()


class TestMain(unittest.TestCase):
    def test_main_is_callable(self):
        self.assertTrue(callable(main))


if __name__ == "__main__":
    unittest.main()
