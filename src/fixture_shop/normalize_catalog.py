def normalize_catalog(skus, lookup):
    return [lookup(sku) for sku in skus]
