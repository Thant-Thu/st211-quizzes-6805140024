"""Dependency injection: hand the class a mock instead of the real gateway."""
from unittest.mock import Mock, patch

import pytest

from lab06_mocking.payment import OrderProcessor, PaymentGateway


def test_order_is_paid_through_the_injected_gateway():
    fake_gateway = Mock()
    fake_gateway.charge.return_value = "SUCCESS-12345"
    processor = OrderProcessor(fake_gateway)

    message = processor.process_order(250)

    assert message == "Order paid: SUCCESS-12345"


def test_patch_object_replaces_one_method_on_a_real_instance():
    gateway = PaymentGateway()
    processor = OrderProcessor(gateway)

    with patch.object(PaymentGateway, "charge", return_value="MOCKED"):
        message = processor.process_order(10)

    assert "MOCKED" in message


def test_real_gateway_is_blocked_so_tests_cannot_charge_money():
    processor = OrderProcessor(PaymentGateway())

    with pytest.raises(RuntimeError):
        processor.process_order(10)
