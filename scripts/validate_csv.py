#!/usr/bin/env python3
"""Structural checks on an exported oracle CSV: columns, duplicates, empty keys, dates."""
import csv, sys, pathlib
from datetime import datetime

COLS = ["k", "divisao", "kickoff_utc", "casa", "fora", "lancado_utc", "odd_h", "odd_d", "odd_a",
        "odu_casa", "ire_casa", "odu_fora", "ire_fora", "voto", "ftr", "c_h", "c_d", "c_a"]
default = pathlib.Path(__file__).resolve().parent.parent / "data" / "bhd_fut_oraculo_2026-11-24.csv"
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else default
rows = list(csv.DictReader(open(path, encoding="utf-8")))
errors = []
missing = [c for c in COLS if c not in rows[0]]
if missing:
    errors.append(f"missing columns: {missing}")
seen = set()
for i, r in enumerate(rows, 2):
    if r["k"] in seen:
        errors.append(f"line {i}: duplicate key {r['k']}")
    seen.add(r["k"])
    if r["voto"] not in ("0", "1", "2"):
        errors.append(f"line {i}: voto={r['voto']!r}")
    for c in ("kickoff_utc", "lancado_utc"):
        try:
            datetime.fromisoformat(r[c])
        except ValueError:
            errors.append(f"line {i}: bad date in {c}")
print(f"{len(rows)} rows, {len(errors)} problems")
for e in errors[:50]:
    print(" ", e)
sys.exit(1 if errors else 0)
