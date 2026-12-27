"""Check both the type and the message of division errors."""
import pytest

from lab01_fundamentals.calculator import divide


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError) as error:
        divide(10, 0)
    assert type(error.value) is ValueError


def test_divide_by_zero_message_is_clear():
    with pytest.raises(ValueError) as error:
        divide(5, 0)
    assert str(error.value) == "Cannot divide by zero"
