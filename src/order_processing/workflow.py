"""Fulfillment transitions for immutable order records."""
from dataclasses import replace
from .models import Order

def mark_packed(order: Order) -> Order:
    return replace(order, status="packed")
