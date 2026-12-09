"""Calculate a single line of the summary."""


def calculate(amount: int, adjustment: int) -> int:
    """Cap the applied credit at the remaining balance."""
    return min(amount, adjustment)
