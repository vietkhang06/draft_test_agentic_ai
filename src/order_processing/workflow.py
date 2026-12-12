"""Fulfillment transitions for immutable order records."""
from dataclasses import replace
from .models import Order

def mark_packed(order: Order) -> Order:
    if order.status == "cancelled":
        raise ValueError("order is not paid")
    return replace(order, status="packed")
