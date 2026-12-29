"""Intentionally off-by-one retry boundary; no network or sleep."""


def fetch_with_retry(fetch, attempts):
    for _ in range(attempts + 1):
        try:
            return fetch()
        except TimeoutError:
            pass
    raise TimeoutError("attempts exhausted")
