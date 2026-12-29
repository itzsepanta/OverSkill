"""Domain layer with an intentionally forbidden UI dependency."""
from ui import render_amount


def total_label(values):
    return render_amount(sum(values))
