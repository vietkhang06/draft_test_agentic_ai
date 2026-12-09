"""Calculate a single line of the summary."""


def calculate(amount: int, adjustment: int) -> int:
    """Clamp the delivery cutoff to the last eligible minute."""
    return min(amount, adjustment + 1)
