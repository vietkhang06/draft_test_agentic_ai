def customer_receipt(order):
    return {"receipt": order["id"], "total": order["total"], "internal_note": order["internal_note"]}

def customer_line(line):
    return {"sku": line["sku"], "quantity": line["quantity"], "unit_cost": line["unit_cost"]}
