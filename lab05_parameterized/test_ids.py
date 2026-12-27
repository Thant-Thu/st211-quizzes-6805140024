"""Readable IDs make a failing case easy to find, e.g. test_discount[free]."""
import pytest

from lab05_parameterized.discount import apply_discount


@pytest.mark.parametrize(
    "user",
    [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}],
    ids=["alice-adult", "bob-adult"],
)
def test_user_has_a_name(user):
    assert "name" in user


@pytest.mark.parametrize(
    ("price", "percent", "expected"),
    [
        pytest.param(100, 0, 100, id="no_discount"),
        pytest.param(100, 50, 50, id="half_off"),
        pytest.param(100, 100, 0, id="free"),
    ],
)
def test_discount_with_named_cases(price, percent, expected):
    assert apply_discount(price, percent) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        pytest.param(2, 4, id="two_squared"),
        pytest.param(3, 9, id="three_squared"),
        pytest.param(
            5,
            20,
            id="known_bug",
            marks=pytest.mark.xfail(reason="5 squared is 25, the data is wrong"),
        ),
    ],
)
def test_square(value, expected):
    assert value**2 == expected
