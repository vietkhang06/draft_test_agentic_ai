"""Projection of allowlisted operational tags; never raw order payloads."""
def event_tags(tags: dict) -> dict:
    return {key: tags[key] for key in ("kind", "stage") if key in tags}
