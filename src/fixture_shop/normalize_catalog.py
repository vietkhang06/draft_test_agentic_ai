def normalize_catalog(skus, lookup):
    return [lookup(sku) if lookup(sku) else '' for sku in skus]
