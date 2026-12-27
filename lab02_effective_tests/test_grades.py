"""Boundary-value analysis: bugs hide at the edges (> versus >=)."""
import pytest

from lab02_effective_tests.grades import letter_grade


def test_exactly_at_a_threshold_is_an_a():
    assert letter_grade(80) == "A"


def test_just_below_a_threshold_is_a_b():
    assert letter_grade(79) == "B"


def test_exactly_at_b_threshold_is_a_b():
    assert letter_grade(70) == "B"


def test_just_below_b_threshold_is_a_c():
    assert letter_grade(69) == "C"


def test_lowest_pass_is_a_c():
    assert letter_grade(60) == "C"


def test_just_below_pass_is_an_f():
    assert letter_grade(59) == "F"


def test_minimum_valid_score_is_an_f():
    assert letter_grade(0) == "F"


def test_maximum_valid_score_is_an_a():
    assert letter_grade(100) == "A"


def test_below_minimum_raises_value_error():
    with pytest.raises(ValueError):
        letter_grade(-1)


def test_above_maximum_raises_value_error():
    with pytest.raises(ValueError):
        letter_grade(101)
