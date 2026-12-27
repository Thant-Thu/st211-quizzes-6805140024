"""Check normal, zero and signed arithmetic results with plain assertions."""
from lab01_fundamentals.calculator import add, divide, multiply, subtract


def test_add():
    cases = [(2, 3, 5), (-1, 1, 0), (0, 0, 0)]
    for left, right, expected in cases:
        actual = add(left, right)
        assert actual == expected, (left, right)


def test_subtract():
    differences = (subtract(10, 4), subtract(0, 5))
    assert differences == (6, -5)


def test_multiply():
    cases = [(3, 4, 12), (5, 0, 0)]
    for left, right, expected in cases:
        assert multiply(left, right) == expected


def test_divide():
    quotients = [divide(10, 2), divide(9, 3)]
    assert quotients == [5, 3]


def test_add_follows_arrange_act_assert():
    # Arrange
    operands = (100, 250)
    expected = 350

    # Act
    result = add(*operands)

    # Assert
    assert result == expected
