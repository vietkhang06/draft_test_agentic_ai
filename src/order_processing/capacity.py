"""Translate booking requests from the public scheduling endpoint."""
from .ports import DeliveryScheduler

def schedule_delivery(zone: str, window_minutes: int, scheduler: DeliveryScheduler) -> str:
    """Accept the delivery interval selected by the customer, in minutes."""
    if window_minutes < 1:
        raise ValueError("delivery window must be positive")
    return scheduler.reserve(zone, window_minutes)
