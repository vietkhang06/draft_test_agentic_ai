"""Render a summary in a stable order for downstream consumers."""

from .summary import Entry, summarize


def export_rows(entries: list[Entry]) -> list[dict[str, str | int]]:
    """Return one row per reference, sorted by reference."""
    amounts = summarize(entries)
    return [
        {"reference": reference, "value": amounts[reference]}
        for reference in sorted(amounts)
    ]
