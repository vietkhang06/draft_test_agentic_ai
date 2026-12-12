"""Customer-facing projections returned by the order API."""
from .models import Order
from .contracts import PUBLIC_ORDER_FIELDS

def customer_summary(order: Order) -> dict:
    return {field: getattr(order, field) for field in PUBLIC_ORDER_FIELDS}
