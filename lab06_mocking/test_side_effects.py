"""side_effect can raise errors, return a sequence, or run a function."""
from unittest.mock import Mock

import pytest

from lab06_mocking.retry import retry_payment


def test_side_effect_can_raise_an_exception():
    gateway = Mock()
    gateway.charge.side_effect = ConnectionError("network down")

    with pytest.raises(ConnectionError, match="network down"):
        gateway.charge(100)


def test_side_effect_list_returns_one_item_per_call():
    mock = Mock()
    mock.next_id.side_effect = [1, 2, 3]

    assert [mock.next_id(), mock.next_id(), mock.next_id()] == [1, 2, 3]


def test_exhausted_side_effect_list_raises_stop_iteration():
    mock = Mock()
    mock.next_id.side_effect = [1]
    mock.next_id()

    with pytest.raises(StopIteration):
        mock.next_id()


def test_side_effect_function_computes_the_result_from_the_input():
    mock = Mock()
    mock.double.side_effect = lambda value: value * 2

    assert mock.double(21) == 42


def test_side_effect_wins_over_return_value():
    mock = Mock(return_value="ignored")
    mock.side_effect = [7]

    assert mock() == 7


def test_retry_succeeds_on_the_third_attempt():
    gateway = Mock()
    gateway.charge.side_effect = [
        ConnectionError("fail 1"),
        ConnectionError("fail 2"),
        "SUCCESS",
    ]

    assert retry_payment(gateway, 100) == "SUCCESS"
    assert gateway.charge.call_count == 3


def test_retry_gives_up_after_the_last_attempt():
    gateway = Mock()
    gateway.charge.side_effect = ConnectionError("always down")

    with pytest.raises(ConnectionError, match="always down"):
        retry_payment(gateway, 100, attempts=2)

    assert gateway.charge.call_count == 2


def test_retry_stops_at_the_first_success():
    gateway = Mock()
    gateway.charge.return_value = "OK"

    retry_payment(gateway, 100)

    gateway.charge.assert_called_once_with(100)


def test_retry_rejects_zero_attempts():
    with pytest.raises(ValueError):
        retry_payment(Mock(), 100, attempts=0)
