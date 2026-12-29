"""Bounded negative control, with no known defect for the stated contract."""


def subtotal(price, quantity):
    if quantity < 0:
        raise ValueError("quantity must be nonnegative")
    return price * quantity
