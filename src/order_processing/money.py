"""Whole-cent arithmetic shared by quotation adapters."""
def percentage(amount: int, basis_points: int) -> int:
    return amount * basis_points // 10000

def payable(subtotal: int, discount: int, delivery: int, tax_bps: int) -> int:
    merchandise = subtotal - discount
    return merchandise + delivery + percentage(merchandise, tax_bps)
