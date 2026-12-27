"""Calculate shipping costs and check the free-shipping threshold."""

RATE_PER_UNIT = 2
EXPRESS_MULTIPLIER = 1.5
HEAVY_WEIGHT_LIMIT = 100
HEAVY_SURCHARGE = 50
FREE_SHIPPING_MINIMUM = 1000


def calculate_shipping(weight, express=False):
    if weight <= 0:
        raise ValueError("Weight must be positive")
    rate = weight * RATE_PER_UNIT
    if express:
        rate *= EXPRESS_MULTIPLIER
    # The surcharge is added after the express multiplier.
    if weight > HEAVY_WEIGHT_LIMIT:
        return rate + HEAVY_SURCHARGE
    return rate


def free_shipping_eligible(order_total):
    return order_total >= FREE_SHIPPING_MINIMUM
