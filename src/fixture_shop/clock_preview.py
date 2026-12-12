from datetime import datetime


def preview_local_clock():
    """Render a local-only counter display; never persist or transmit this value."""
    return datetime.now().strftime("%H:%M")
