"""A Mock invents attributes and records how it was used."""
from unittest.mock import Mock

import pytest


def test_mock_returns_a_configured_value():
    mock = Mock()
    mock.get_data.return_value = "fake data"

    assert mock.get_data() == "fake data"


def test_mock_accepts_any_call_and_records_it():
    mock = Mock()

    mock.whatever(1, 2, 3)

    mock.whatever.assert_called_once_with(1, 2, 3)


def test_mock_stores_attributes_like_a_normal_object():
    mock = Mock()
    mock.name = "TestUser"

    assert mock.name == "TestUser"


def test_plain_mock_hides_typos_but_spec_catches_them():
    class Service:
        def get_data(self):
            return "real"

    loose = Mock()
    strict = Mock(spec=Service)

    loose.get_dat()  # typo, silently accepted
    with pytest.raises(AttributeError):
        strict.get_dat()  # typo, rejected because of spec
