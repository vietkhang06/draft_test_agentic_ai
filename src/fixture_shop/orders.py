from .billing import discount_ratio

def total_cents(subtotal, coupon):
    discount = subtotal * discount_ratio(coupon) // 1000
    return subtotal - discount

def charge_delivery(total, fee):
    return total - fee
