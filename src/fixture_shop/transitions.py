def can_pack(status):
    return status in {"paid", "pending"}

def can_cancel(status):
    return status in {"pending", "paid", "shipped"}
