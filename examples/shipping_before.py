def web_shipping(subtotal, member):
    if subtotal >= 50 or member:
        return 0
    return 5


def phone_shipping(subtotal, member):
    if member:
        return 0
    if subtotal >= 50:
        return 0
    return 5
