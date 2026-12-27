"""Convert canonical Roman numerals to integers."""

VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

DIGITS = (
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
)


def int_to_roman(number):
    if not 1 <= number <= 3999:
        raise ValueError("Number must be between 1 and 3999")

    parts = []
    for value, symbol in DIGITS:
        count, number = divmod(number, value)
        parts.append(symbol * count)

    return "".join(parts)


def roman_to_int(numeral):
    if not numeral or any(char not in VALUES for char in numeral):
        raise ValueError("Invalid Roman numeral")

    total = 0
    previous = 0

    for char in reversed(numeral):
        value = VALUES[char]
        total += -value if value < previous else value
        previous = value

    if not 1 <= total <= 3999 or int_to_roman(total) != numeral:
        raise ValueError("Invalid Roman numeral")

    return total