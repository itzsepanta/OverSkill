"""Corrected quantity guard; no known defect for the bounded contract."""


def subtotal(price, quantity):
    if quantity < 0:
        raise ValueError("quantity must be nonnegative")
    return price * quantity
