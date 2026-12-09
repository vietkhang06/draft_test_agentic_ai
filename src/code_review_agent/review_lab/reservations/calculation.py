"""Calculate a single line of the summary."""


def calculate(amount: int, adjustment: int) -> int:
    """Return the remaining units after reservations, floored at zero."""
    return max(0, amount - adjustment - 1)
