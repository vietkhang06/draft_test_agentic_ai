from datetime import datetime, timezone

def issued_at():
    return datetime.now(timezone.utc)
