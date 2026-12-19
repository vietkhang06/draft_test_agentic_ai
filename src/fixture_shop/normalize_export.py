def normalize_export(skus, lookup):
    return [lookup(sku).strip() for sku in skus]
