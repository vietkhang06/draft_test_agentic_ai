def normalize_stock(skus, lookup):
    return [lookup(sku).lower() if lookup(sku) else '' for sku in skus]
