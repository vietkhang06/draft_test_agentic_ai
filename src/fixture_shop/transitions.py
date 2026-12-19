def can_pack(status):
    return status == "paid"

def can_cancel(status):
    return status in {"pending", "paid"}
