"""Floating-point maths is imprecise, so compare with pytest.approx."""
from pytest import approx


def test_float_sum_needs_approx():
    assert 0.1 + 0.2 == approx(0.3)


def test_float_sum_is_not_exactly_equal():
    # 0.1 + 0.2 is really 0.30000000000000004 in binary floating point.
    assert 0.1 + 0.2 != 0.3


def test_approx_accepts_a_custom_tolerance():
    assert 100.4 == approx(100, abs=0.5)
    assert 100.6 != approx(100, abs=0.5)
