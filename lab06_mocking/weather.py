"""Code that depends on something unpredictable (a temperature sensor)."""
import random


def get_temperature():
    """Pretend sensor: its value changes, so tests must not depend on it."""
    return random.randint(-10, 40)


def describe_weather():
    temperature = get_temperature()
    if temperature >= 30:
        return "Hot"
    if temperature >= 15:
        return "Pleasant"
    if temperature >= 0:
        return "Cold"
    return "Freezing"
