def normalize_export(skus, lookup):
    return [lookup(sku).strip() if lookup(sku) else '' for sku in skus]
