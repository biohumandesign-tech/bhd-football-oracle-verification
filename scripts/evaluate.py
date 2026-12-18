#!/usr/bin/env python3
"""Evaluate the main Ifa rule on an exported CSV, using only the published rules.

Rule (REGRAS_oraculo_ifa_declaracao_EN.md, section 3): when the two verdicts differ, the bet is the
win of the team with ire. The judge is the implied probability of the closing 1X2 odds, normalised
without margin. Eligible game: a vote, a result (FTR) and a complete trio of closing odds; games
marked as excluded are left out. The test is one-sided with an exact Poisson-binomial p.
Before 1600 eligible games the figures are tracking only.
"""
import csv, math, sys, pathlib

default = pathlib.Path(__file__).resolve().parent.parent / "data" / "bhd_fut_oraculo_2026-11-24.csv"
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else default
rows = list(csv.DictReader(open(path, encoding="utf-8")))


def probs(r):
    try:
        h, d, a = (float(r[k]) for k in ("c_h", "c_d", "c_a"))
    except ValueError:
        return None
    s = 1 / h + 1 / d + 1 / a
    return {"H": 1 / h / s, "D": 1 / d / s, "A": 1 / a / s}, {"H": h, "D": d, "A": a}


def collect(vote_col):
    out = []
    for r in rows:
        if r[vote_col] not in ("1", "2") or not r["ftr"] or r["excluido"]:
            continue
        pr = probs(r)
        if pr is None:
            continue
        side = "H" if r[vote_col] == "1" else "A"
        out.append((pr[0][side], pr[1][side], r["ftr"] == side))
    return out


def poisson_binomial_tail(ps, k):
    """P(X >= k) for a sum of independent Bernoulli(p_i)."""
    dist = [1.0]
    for p in ps:
        new = [0.0] * (len(dist) + 1)
        for i, q in enumerate(dist):
            new[i] += q * (1 - p)
            new[i + 1] += q * p
        dist = new
    return sum(dist[k:])


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 2
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return centre - half, centre + half


def report(title, data):
    n = len(data)
    hits = sum(x[2] for x in data)
    expected = sum(x[0] for x in data)
    lo, hi = wilson(hits, n)
    roi = sum((x[1] - 1) if x[2] else -1 for x in data) / n if n else float("nan")
    p = poisson_binomial_tail([x[0] for x in data], hits) if n else float("nan")
    print(f"{title}")
    print(f"  eligible games        : {n}")
    print(f"  hits                  : {hits} ({hits / n:.1%}), Wilson 95% CI {lo:.1%} to {hi:.1%}")
    print(f"  expected by the odds  : {expected:.1f} ({expected / n:.1%})")
    print(f"  one-sided exact p     : {p:.4f}")
    print(f"  ROI at closing odds   : {roi:+.1%}")


report("Main rule (Ifa vote)", collect("voto"))
report("Paired control (random side, same structure)", collect("ctl_voto"))
print("Before 1600 eligible games this is tracking only, not a conclusion.")
