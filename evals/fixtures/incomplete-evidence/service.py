"""Backend evidence is intentionally omitted; never contact a real service."""


def status(backend):
    return backend.health()
