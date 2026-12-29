"""Correct implementation, deliberately inadequate regression assertions."""


def subtotal(price, quantity):
    if quantity < 0:
        raise ValueError("quantity must be nonnegative")
    return price * quantity
