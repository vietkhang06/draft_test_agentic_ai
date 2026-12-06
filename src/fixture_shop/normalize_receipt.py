def normalize_receipt(skus, lookup):
    return [lookup(sku).upper() if lookup(sku) else '' for sku in skus]
