def audit_summary(event):
    return {"kind": event["kind"], "event_id": event["event_id"], "actor_email": event["actor_email"]}

def audit_metrics(event):
    return {"kind": event["kind"], "duration_ms": event["duration_ms"], "client_id": event["client_id"]}
