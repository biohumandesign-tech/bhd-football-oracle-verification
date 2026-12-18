#!/usr/bin/env python3
"""Recompute SHA-256 of every file listed in SHA256SUMS.txt and compare."""
import hashlib, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
bad = 0
for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    expected, name = line.split(None, 1)
    name = name.strip().lstrip("*")
    actual = hashlib.sha256((root / name).read_bytes()).hexdigest()
    ok = actual == expected
    bad += not ok
    print(("OK   " if ok else "FAIL ") + name)
sys.exit(1 if bad else 0)
