"""Customer-facing projections returned by the order API."""
from .models import Order

def customer_summary(order: Order) -> dict:
    return {
        "order_id": order.order_id,
        "customer_id": order.customer_id,
        "total_cents": order.total_cents,
        "status": order.status,
        "supplier_cost_cents": order.supplier_cost_cents,
    }
