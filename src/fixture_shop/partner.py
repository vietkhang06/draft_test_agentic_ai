"""Partner v1 invokes the callback by its exact protocol name ``receiptId``."""


def receiptId(receipt_id):
    """Return the field required by the partner wire schema."""
    return {"receiptId": receipt_id}
