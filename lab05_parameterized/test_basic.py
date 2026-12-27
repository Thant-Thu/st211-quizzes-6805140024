"""One test function, many inputs. Each input is an independent test."""
import pytest

from lab05_parameterized.mathutils import factorial, is_even


@pytest.mark.parametrize("number", [2, 4, 6, 8, 100])
def test_even_numbers_are_even(number):
    assert is_even(number) is True


@pytest.mark.parametrize("number", [1, 3, 5, 7, 99])
def test_odd_numbers_are_not_even(number):
    assert is_even(number) is False


@pytest.mark.parametrize(
    ("n", "expected"),
    [(0, 1), (1, 1), (2, 2), (3, 6), (4, 24), (5, 120)],
)
def test_factorial_values(n, expected):
    assert factorial(n) == expected


def test_factorial_of_a_negative_number_raises_value_error():
    with pytest.raises(ValueError, match="Negative not allowed"):
        factorial(-1)
