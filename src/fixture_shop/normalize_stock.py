def normalize_stock(skus, lookup):
    return [lookup(sku).lower() for sku in skus]
