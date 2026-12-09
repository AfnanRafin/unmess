def _shipping_cost(subtotal, member):
    return 0 if member or subtotal >= 50 else 5


def web_shipping(subtotal, member):
    return _shipping_cost(subtotal, member)


def phone_shipping(subtotal, member):
    return _shipping_cost(subtotal, member)
