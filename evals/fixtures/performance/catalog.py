"""Intentionally quadratic exact-match lookup with deterministic probe counts."""


def contains_each(values, requested):
    return [value in values for value in requested]
