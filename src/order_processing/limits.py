"""Validate the line count accepted by checkout endpoints."""
from .contracts import MAX_BATCH_LINES

def validate_batch(size: int) -> int:
    if size < 1:
        raise ValueError("empty batch")
    if size >= MAX_BATCH_LINES:
        raise ValueError("batch too large")
    return size
