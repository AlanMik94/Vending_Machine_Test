"""Tests for vending_machine.money.format_cents."""

import pytest
from vending_machine.money import format_cents


@pytest.mark.parametrize(
    "cents, expected",
    [
        (0, "0.00"),
        (5, "0.05"),
        (100, "1.00"),
        (125, "1.25"),
        (100000, "1000.00"),
    ],
)
def test_format_cents(cents: int, expected: str) -> None:
    assert format_cents(cents) == expected
