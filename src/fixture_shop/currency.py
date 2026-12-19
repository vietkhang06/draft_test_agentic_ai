"""Presentation helpers for a checkout receipt."""

def format_cents(value):
    sign = "-" if value < 0 else ""
    whole, remainder = divmod(abs(value), 100)
    return f"{sign}{whole}.{remainder:02d}"
