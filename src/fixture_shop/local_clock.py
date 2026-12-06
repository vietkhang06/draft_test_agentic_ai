from datetime import datetime

def local_display_time():
    """Local display only; never persisted as an event timestamp."""
    return datetime.now()
