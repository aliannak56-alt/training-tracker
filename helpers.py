"""Small helper functions that other programs can import."""


def safe_float(text: str) -> float | None:
    """Return the number in text, or None if it is not a number."""
    try:
        return float(text.replace(",", "."))
    except ValueError:
        return None


def ask_int(prompt: str) -> int:
    """Ask until the user types a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
