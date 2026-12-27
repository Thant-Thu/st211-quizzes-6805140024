"""Small arithmetic functions for the first testing lab."""


def add(a, b):
    """Return the sum of the two operands."""
    return a + b


def subtract(a, b):
    """Subtract the second operand from the first."""
    return a - b


def multiply(a, b):
    """Return the product of the two operands."""
    return a * b


def divide(a, b):
    """Divide two values, rejecting a zero divisor with a clear error."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    quotient = a / b
    return quotient
