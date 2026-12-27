"""Every branch of shipping.py is exercised and every result is verified."""
import pytest

from lab07_coverage.shipping import calculate_shipping, free_shipping_eligible


def test_standard_shipping_is_two_per_weight_unit():
    assert calculate_shipping(10) == 20


def test_express_shipping_costs_fifty_percent_more():
    assert calculate_shipping(10, express=True) == 30


def test_heavy_parcel_pays_a_surcharge():
    assert calculate_shipping(150) == 350  # 150 * 2 + 50


def test_surcharge_starts_above_one_hundred():
    assert calculate_shipping(100) == 200
    assert calculate_shipping(101) == 252  # 101 * 2 + 50


def test_express_and_heavy_combine():
    assert calculate_shipping(200, express=True) == 650  # 200 * 2 * 1.5 + 50


@pytest.mark.parametrize("bad_weight", [0, -5])
def test_non_positive_weight_raises_value_error(bad_weight):
    with pytest.raises(ValueError, match="Weight must be positive"):
        calculate_shipping(bad_weight)


@pytest.mark.parametrize(
    ("total", "eligible"),
    [(999, False), (1000, True), (1500, True)],
)
def test_free_shipping_threshold(total, eligible):
    assert free_shipping_eligible(total) is eligible
