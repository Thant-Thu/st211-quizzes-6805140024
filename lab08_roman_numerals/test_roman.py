import pytest

from .roman import int_to_roman, roman_to_int


@pytest.mark.parametrize(
    ("numeral", "expected"),
    [
        ("I", 1),
        ("IV", 4),
        ("IX", 9),
        ("XLII", 42),
        ("MCMXCIV", 1994),
        ("MMMCMXCIX", 3999),
    ],
)
def test_valid_numerals(numeral, expected):
    assert roman_to_int(numeral) == expected
    assert int_to_roman(expected) == numeral


@pytest.mark.parametrize(
    "numeral",
    ["", "IIII", "VV", "IC", "ABC", "iv"],
)
def test_invalid_numerals_are_rejected(numeral):
    with pytest.raises(ValueError):
        roman_to_int(numeral)


@pytest.mark.parametrize("number", [0, -1, 4000])
def test_numbers_outside_range_are_rejected(number):
    with pytest.raises(ValueError):
        int_to_roman(number)