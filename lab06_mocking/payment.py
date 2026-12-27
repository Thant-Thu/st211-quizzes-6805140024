"""Process orders through an injected payment gateway."""


def _validate_amount(amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")


class PaymentGateway:
    def charge(self, amount):
        raise RuntimeError("The real gateway must never be used in tests")


class OrderProcessor:
    def __init__(self, gateway):
        self.gateway = gateway

    def process_order(self, amount):
        _validate_amount(amount)
        receipt = self.gateway.charge(amount)
        return f"Order paid: {receipt}"
