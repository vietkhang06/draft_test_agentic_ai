"""Adapter for the supported v2 public order identifier format."""
def order_reference(order_id: str) -> str:
    return "ORD-" + order_id
