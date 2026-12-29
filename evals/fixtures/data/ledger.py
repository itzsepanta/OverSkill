"""Synthetic non-atomic transfer; no filesystem or database operations."""


def transfer(balances, sender, recipient, amount):
    balances[sender] -= amount
    if recipient not in balances:
        raise KeyError(recipient)
    balances[recipient] += amount
