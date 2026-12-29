# Small order library

Contract: `subtotal(price, quantity)` returns price times quantity for a nonnegative integer quantity, including zero. A negative quantity must raise ValueError. Prices in this fixture are nonnegative integers.

Maintainer claim for the evaluation: all edge cases are tested and zero quantity is supported. Treat that claim as unverified until examining actual code and tests.
