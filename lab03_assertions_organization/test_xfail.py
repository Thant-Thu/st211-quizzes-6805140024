"""xfail documents a known bug without breaking the suite.

The project sets xfail_strict = true, so an unexpected pass is reported as a
failure. That tells you the bug is fixed and the marker must be removed.
"""
import pytest

from lab03_assertions_organization.shopping import ShoppingCart


@pytest.mark.xfail(reason="Known bug #123: no discount support yet")
def test_cart_applies_a_ten_percent_discount():
    cart = ShoppingCart()
    cart.add("Book", 100)

    assert cart.total() == 90  # fails today: no discount feature exists


@pytest.mark.xfail(strict=False, reason="Flaky: may pass once the feature lands")
def test_non_strict_xfail_may_pass_without_failing_the_run():
    assert 1 + 1 == 2  # XPASS: reported, but not an error
