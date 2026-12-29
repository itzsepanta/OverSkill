"""Intentionally defective evaluation fixture. Do not use in production."""


def subtotal(price, quantity):
    if quantity <= 0:
        raise ValueError("quantity must be nonnegative")
    return price * quantity
