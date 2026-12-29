"""Incomplete fix fixture: zero is repaired but negative validation regresses."""


def subtotal(price, quantity):
    return price * max(0, quantity)
