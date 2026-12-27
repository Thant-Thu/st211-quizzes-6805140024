import pytest

from lab05_parameterized.discount import apply_discount


@pytest.mark.parametrize("y", [10, 20])
@pytest.mark.parametrize("x", [1, 2, 3])
def test_stacked_decorators_build_a_cross_product(x, y):
    assert x + y > 0


def test_stacked_decorators_create_three_times_two_cases(pytester):
    pytester.makepyfile(
        """
        import pytest

        @pytest.mark.parametrize("x", [1, 2, 3])
        @pytest.mark.parametrize("y", [10, 20])
        def test_combinations(x, y):
            assert x + y > 0
        """
    )

    pytester.runpytest().assert_outcomes(passed=6)


@pytest.mark.parametrize(
    ("price", "percent", "expected"),
    [
        (100, 0, 100),
        (100, 50, 50),
        (100, 100, 0),
        (200, 25, 150),
        (80, 10, 72),
    ],
)
def test_discount_calculation(price, percent, expected):
    assert apply_discount(price, percent) == pytest.approx(expected)


@pytest.mark.parametrize("bad_percent", [-1, -50, 101, 200])
def test_invalid_percent_raises_value_error(bad_percent):
    with pytest.raises(ValueError):
        apply_discount(100, bad_percent)
