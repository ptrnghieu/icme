"""EW-F of BALANCE by rate, averaged over the three sampling runs (data/calibrated_rate_v77.json), and the rate at its maximum (parabola in log rate, as in v77)."""
import numpy as np


def rate_curve(cal, model, benchmark, key):
    r = [cal[f"{model}/{benchmark}/run{i}"] for i in (1, 2, 3)]; assert all(x["grid"] == r[0]["grid"] for x in r)
    return list(r[0]["grid"]), np.mean([x[key]["ewf"] for x in r], 0)


def best_rate(grid, e):
    i = int(np.argmax(e)); x = np.log(grid)
    if 0 < i < len(e) - 1: a, b, _ = np.polyfit(x[i - 1:i + 2], e[i - 1:i + 2], 2); return float(np.exp(-b / (2 * a)))
    return float(grid[i])
