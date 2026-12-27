"""Related tests grouped in a class. Each test builds its own cart."""
import pytest

from lab03_assertions_organization.shopping import ShoppingCart


class TestShoppingCart:
    def test_new_cart_is_empty(self):
        cart = ShoppingCart()

        assert cart.count() == 0

    def test_new_cart_total_is_zero(self):
        cart = ShoppingCart()

        assert cart.total() == 0

    def test_add_item_increases_count(self):
        cart = ShoppingCart()

        cart.add("Book", 20)

        assert cart.count() == 1

    def test_total_sums_prices(self):
        cart = ShoppingCart()
        cart.add("Book", 20)
        cart.add("Pen", 5)

        assert cart.total() == 25

    def test_negative_price_is_rejected(self):
        cart = ShoppingCart()

        with pytest.raises(ValueError, match="Price cannot be negative"):
            cart.add("Broken", -1)
