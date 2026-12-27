"""patch() swaps the unpredictable dependency so each test pins one fact."""
from unittest.mock import patch

import pytest

TARGET = "lab06_mocking.weather.get_temperature"


def test_unpatched_result_is_always_a_known_description():
    from lab06_mocking.weather import describe_weather

    # Weak test: it cannot check an exact answer because the input is random.
    assert describe_weather() in {"Hot", "Pleasant", "Cold", "Freezing"}


@pytest.mark.parametrize(
    ("temperature", "expected"),
    [
        (40, "Hot"),
        (30, "Hot"),
        (29, "Pleasant"),
        (15, "Pleasant"),
        (14, "Cold"),
        (0, "Cold"),
        (-1, "Freezing"),
    ],
)
def test_description_for_each_temperature_boundary(temperature, expected):
    from lab06_mocking.weather import describe_weather

    with patch(TARGET, return_value=temperature):
        assert describe_weather() == expected


@patch(TARGET)
def test_patch_as_decorator_injects_the_mock(mock_temperature):
    from lab06_mocking.weather import describe_weather

    mock_temperature.return_value = 5

    assert describe_weather() == "Cold"
    mock_temperature.assert_called_once_with()
