"""Small numeric helpers for the parameterization lab."""
from math import factorial as integer_factorial


def is_even(n):
    remainder = n % 2
    return remainder == 0


def factorial(n):
    if n < 0:
        raise ValueError("Negative not allowed")
    return integer_factorial(n)
