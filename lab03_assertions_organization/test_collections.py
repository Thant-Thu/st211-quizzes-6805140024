"""Assertions that fit lists, dictionaries and sets."""


def test_lists_are_equal_when_order_and_items_match():
    assert [1, 2, 3] == [1, 2, 3]


def test_list_order_matters_until_sorted():
    result = [3, 1, 2]

    assert result != [1, 2, 3]
    assert sorted(result) == [1, 2, 3]


def test_dictionary_key_order_does_not_matter():
    expected = {"name": "Alice", "age": 30}
    actual = {"age": 30, "name": "Alice"}

    assert actual == expected


def test_set_intersection_keeps_only_shared_items():
    assert {1, 2, 3} & {2, 3, 4} == {2, 3}


def test_membership_assertions():
    assert "banana" in ["apple", "banana"]
    assert "cherry" not in ["apple", "banana"]
