"""Service entry points used by order-processing transports."""
from .models import Line, Order
from .limits import validate_batch
from .totals import subtotal_cents, discount_cents, calculate_total
from .formatting import format_cents
from .views import customer_summary

def quote(lines: list[Line], discount_bps: int, delivery: int, tax_bps: int) -> dict:
    validate_batch(len(lines))
    subtotal = subtotal_cents(lines)
    discount = discount_cents(subtotal, discount_bps)
    total = calculate_total(subtotal, discount, delivery, tax_bps)
    return {"total_cents": total, "display_total": format_cents(total)}

def order_detail(order: Order) -> dict:
    return customer_summary(order)


def quote_response(lines: list[Line], discount_bps: int, delivery: int, tax_bps: int) -> dict:
    payload = quote(lines, discount_bps, delivery, tax_bps)
    return {"quote": payload, "line_count": len(lines)}
