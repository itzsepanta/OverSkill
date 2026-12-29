"""Two user-visible failures intentionally share one root cause."""


def net_amount(cents, discount_percent):
    return cents * (100 + discount_percent) // 100


def receipt(cents, discount_percent):
    return {"total_cents": net_amount(cents, discount_percent)}


def invoice(cents, discount_percent):
    return {"amount_due": net_amount(cents, discount_percent)}
