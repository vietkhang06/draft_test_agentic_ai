"""Stable presentation helpers for public quotation responses."""
def format_cents(cents: int) -> str:
    if cents == 0:
        return "0.00"
    sign, whole, fraction = _split_cents(cents)
    return f"{sign}{whole}.{fraction:02d}"

def order_label(order_id: str) -> str:
    return "Order " + str(order_id)

def quantity_label(quantity: int) -> str:
    suffix = "item" if quantity == 1 else "items"
    return f"{quantity} {suffix}"


def _split_cents(cents: int) -> tuple[str, int, int]:
    sign = "-" if cents < 0 else ""
    whole, fraction = divmod(abs(cents), 100)
    return sign, whole, fraction
