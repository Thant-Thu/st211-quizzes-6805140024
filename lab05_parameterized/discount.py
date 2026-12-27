"""Calculate the price after applying a percentage discount."""


def apply_discount(price, percent):
    if percent < 0 or percent > 100:
        raise ValueError("Percent must be 0-100")
    retained_fraction = 1 - percent / 100
    return price * retained_fraction
