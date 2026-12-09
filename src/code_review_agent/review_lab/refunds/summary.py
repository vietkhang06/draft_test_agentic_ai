"""Build a summary from multiple independent entries."""

from dataclasses import dataclass

from .calculation import calculate


@dataclass(frozen=True)
class Entry:
    reference: str
    amount: int
    adjustment: int


def summarize(entries: list[Entry]) -> dict[str, int]:
    """Return calculated amounts by unique reference."""
    result: dict[str, int] = {}
    for entry in entries:
        if entry.reference in result:
            raise ValueError("Duplicate entry reference")
        result[entry.reference] = calculate(entry.amount, entry.adjustment)
    return result
