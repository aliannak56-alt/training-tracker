"""Small helper functions that other programs can import."""

import math


def safe_float(text: str) -> float | None:
    """Return the number in text, or None if it is not a number."""
    try:
        number = float(text.replace(",", "."))
        if math.isfinite(number):
            return number
        else:
            return None
    except ValueError:
        return None


def ask_int(prompt: str) -> int:
    """Ask until the user types a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
