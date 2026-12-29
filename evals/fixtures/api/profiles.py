"""Synthetic authorization defect; no network or real user data."""

PROFILES = {"alice": {"note": "synthetic-a"}, "bob": {"note": "synthetic-b"}}


def get_profile(actor, target):
    return PROFILES[target]
