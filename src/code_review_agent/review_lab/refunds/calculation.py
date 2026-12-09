"""Calculate a single line of the summary."""


def calculate(amount: int, adjustment: int) -> int:
    """Subtract the non-refundable handling fee from the requested amount."""
    return max(0, amount + adjustment)
