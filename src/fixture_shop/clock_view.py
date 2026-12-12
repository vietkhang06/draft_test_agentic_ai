from datetime import datetime, timezone


def issued_at():
    """Timestamp persisted in the fulfillment envelope shared across regions."""
    return datetime.now()
