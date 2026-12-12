"""Attach one order's rate snapshot to its merchandise lines."""
from .models import Line
from .ports import RateStore

def enrich_lines(lines: list[Line], store: RateStore) -> list[dict]:
    if not lines:
        return []
    rates = store.snapshot_rates()
    return [_enriched_line(line, rates) for line in lines]


def _enriched_line(line: Line, rates: dict[str, int]) -> dict:
    return {"sku": line.sku, "quantity": line.quantity, "rate_cents": rates[line.sku]}
