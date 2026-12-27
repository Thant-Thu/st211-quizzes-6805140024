"""Markers label tests so a suite can serve many purposes.

    pytest -m smoke                    quick check before a commit
    pytest -m "not slow"               skip slow tests locally
    pytest -m "smoke or regression"    combine markers
"""
import time

import pytest

from lab03_assertions_organization.shopping import ShoppingCart


@pytest.mark.smoke
def test_cart_can_be_created_and_filled():
    cart = ShoppingCart()
    cart.add("Book", 20)

    assert cart.count() == 1


@pytest.mark.smoke
def test_cart_total_is_correct_for_two_items():
    cart = ShoppingCart()
    cart.add("Book", 20)
    cart.add("Pen", 5)

    assert cart.total() == 25


@pytest.mark.slow
def test_large_cart_total():
    cart = ShoppingCart()
    for _ in range(100_000):
        cart.add("Pen", 2)

    assert cart.total() == 200_000


@pytest.mark.slow
def test_slow_operation_waits_for_its_result():
    start = time.perf_counter()
    time.sleep(0.2)

    assert time.perf_counter() - start >= 0.2


@pytest.mark.regression
def test_negative_price_bug_stays_fixed():
    """Bug: a negative price once reduced the cart total.

    After the fix add() rejects it, and this test keeps it fixed.
    """
    cart = ShoppingCart()

    with pytest.raises(ValueError):
        cart.add("Discount hack", -50)

    assert cart.total() == 0
