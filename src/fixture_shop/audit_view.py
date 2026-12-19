def audit_summary(event):
    return {"kind": event["kind"], "event_id": event["event_id"]}

def audit_metrics(event):
    return {"kind": event["kind"], "duration_ms": event["duration_ms"]}
