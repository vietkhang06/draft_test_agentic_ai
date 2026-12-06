def reserve(stock, quantity):
    if quantity < 1:
        raise ValueError("quantity must be positive")
    return stock - quantity
