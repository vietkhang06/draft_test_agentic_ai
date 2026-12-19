def customer_receipt(order):
    return {"receipt": order["id"], "total": order["total"]}

def customer_line(line):
    return {"sku": line["sku"], "quantity": line["quantity"]}
