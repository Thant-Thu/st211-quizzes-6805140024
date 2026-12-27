"""Check how a dependency was used, including calls that must not happen."""
from unittest.mock import Mock

import pytest

from lab06_mocking.payment import OrderProcessor


def test_gateway_is_charged_exactly_once_with_the_amount():
    gateway = Mock()
    gateway.charge.return_value = "OK"

    OrderProcessor(gateway).process_order(250)

    gateway.charge.assert_called_once_with(250)
    assert gateway.charge.call_count == 1


@pytest.mark.parametrize("bad_amount", [0, -1, -250])
def test_invalid_amount_never_reaches_the_gateway(bad_amount):
    gateway = Mock()

    with pytest.raises(ValueError):
        OrderProcessor(gateway).process_order(bad_amount)

    gateway.charge.assert_not_called()


def test_every_order_triggers_one_charge():
    gateway = Mock()
    processor = OrderProcessor(gateway)

    processor.process_order(10)
    processor.process_order(20)

    assert gateway.charge.call_count == 2
    gateway.charge.assert_called_with(20)  # the most recent call
