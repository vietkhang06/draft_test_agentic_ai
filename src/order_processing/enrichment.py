"""Attach one order's rate snapshot to its merchandise lines."""
from .models import Line
from .ports import RateStore

def enrich_lines(lines: list[Line], store: RateStore) -> list[dict]:
    if not lines:
        return []
    result = []
    for line in lines:
        rates = store.snapshot_rates()
        result.append({
            "sku": line.sku,
            "quantity": line.quantity,
            "rate_cents": rates[line.sku],
        })
    return result
