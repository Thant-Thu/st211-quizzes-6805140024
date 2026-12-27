"""Imports the sensor by name, so this module owns its own reference to it."""
from lab06_mocking.weather import get_temperature


def current_temperature():
    return get_temperature()
