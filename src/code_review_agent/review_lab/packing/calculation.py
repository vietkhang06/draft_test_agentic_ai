"""Calculate a single line of the summary."""


def calculate(amount: int, adjustment: int) -> int:
    """Round up the item count by the positive packing capacity."""
    return (amount + adjustment - 1) // adjustment
