"""Reserve quantities before the fulfillment transition is recorded."""
def reserve(stock: int, quantity: int) -> int:
    if quantity < 1:
        raise ValueError("quantity must be positive")
    return stock - quantity
