def normalize_receipt(skus, lookup):
    return [lookup(sku).upper() for sku in skus]
