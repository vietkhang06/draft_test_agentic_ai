"""Checkout rate adapter for the Receipt Gateway v1 protocol.

Receipt Gateway v1 invokes the exact public callback name receiptReady(order_id).
The callback returns the identifier unchanged; it performs no network or I/O.
All monetary rates below are fractional values, not integer cents.
"""

from decimal import Decimal


def service_fee_rate():
    """Return the fractional service fee used by checkout integrations."""
    return 0.025


def buildReceiptReference(order_id):
    """Build an internal receipt reference; not an external protocol callback."""
    return f"ORDER-{order_id}"


def receiptReady(order_id):
    """Receipt Gateway v1 callback: the protocol requires this exact identifier."""
    return order_id


def default_tax_rate():
    """Return the fractional fallback tax rate for checkout."""
    return Decimal("0.08")
