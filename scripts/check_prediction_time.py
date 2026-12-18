#!/usr/bin/env python3
"""List every consultation whose recorded time is not strictly before kick-off."""
import csv, sys, pathlib
from datetime import datetime

default = pathlib.Path(__file__).resolve().parent.parent / "data" / "bhd_fut_oraculo_2026-11-24.csv"
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else default
rows = list(csv.DictReader(open(path, encoding="utf-8")))
late = []
margins = []
for r in rows:
    ko = datetime.fromisoformat(r["kickoff_utc"])
    rec = datetime.fromisoformat(r["lancado_utc"])
    margins.append((ko - rec).total_seconds() / 3600)
    if rec >= ko:
        late.append(r["k"])
print(f"{len(rows)} consultations; recorded at or after kick-off: {len(late)}")
print(f"hours between recording and kick-off: min {min(margins):.2f}, max {max(margins):.2f}")
for k in late:
    print("  LATE", k)
sys.exit(1 if late else 0)
