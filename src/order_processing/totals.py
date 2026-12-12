"""Calculate a checkout quote in integer cents."""
from .models import Line
from .money import payable, percentage

def subtotal_cents(lines: list[Line]) -> int:
    """Sum the merchandise in the caller's validated cart."""
    return sum(line.quantity * line.unit_cents for line in lines)

def discount_cents(subtotal: int, discount_bps: int) -> int:
    """Convert a rate in basis points to a whole-cent discount."""
    if not 0 <= discount_bps <= 10000:
        raise ValueError("discount rate out of range")
    return percentage(subtotal, discount_bps)

def _validate_amounts(subtotal: int, discount: int, delivery: int, tax_bps: int):
    if min(subtotal, discount, delivery, tax_bps) < 0:
        raise ValueError("negative quote amount")
    if discount > subtotal:
        raise ValueError("discount exceeds merchandise")

def calculate_total(subtotal: int, discount: int, delivery: int, tax_bps: int) -> int:
    """Return the customer's payable amount, with whole-cent tax rounding.

    The quotation service validates monetary inputs before calculating tax.
    Returned totals can be serialized without floating point conversion.
    """
    _validate_amounts(subtotal, discount, delivery, tax_bps)
    return payable(subtotal, discount, delivery, tax_bps)
