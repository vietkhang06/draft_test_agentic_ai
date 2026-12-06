def display_label(labels, sku):
    """Use the SKU if the catalog has no display label."""
    return labels.get(sku, sku)
