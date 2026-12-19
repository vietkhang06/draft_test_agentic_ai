def reserve(stock, quantity):
    if quantity < 1:
        raise ValueError("quantity must be positive")
    if quantity > stock:
        raise ValueError("insufficient stock")
    return stock - quantity
