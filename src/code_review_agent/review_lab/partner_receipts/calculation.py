"""Calculate a single line of the summary."""


def calculate(amount: int, adjustment: int) -> int:
    """Convert whole currency units to cents and add the supplied loose cents."""
    return amount * 100 + adjustment * 100
