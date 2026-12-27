"""Golden rule: patch where an object is USED, not where it is defined."""
from unittest.mock import patch

from lab06_mocking.golden_rule import current_temperature


def test_patching_the_definition_does_not_affect_a_from_import():
    with patch("lab06_mocking.weather.get_temperature", return_value=99):
        result = current_temperature()

    assert result != 99  # the real function still ran; 99 is outside -10..40


def test_patching_where_it_is_used_works():
    with patch("lab06_mocking.golden_rule.get_temperature", return_value=99):
        result = current_temperature()

    assert result == 99
