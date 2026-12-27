"""First examples of arranging data and checking results with assert."""


def test_addition():
    numbers = (1, 1)
    total = sum(numbers)
    assert total == 2


def test_string_upper():
    word = "hello"
    uppercased = word.upper()
    assert uppercased == "HELLO"


def test_list_length():
    fruits = ["apple", "banana", "cherry"]
    size = len(fruits)
    assert size == 3
