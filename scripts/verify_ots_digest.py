#!/usr/bin/env python3
"""Check that the digest stored inside each .ots file equals the SHA-256 of the file it stamps.

This is only the first half of a verification. It proves which file the timestamp refers to.
The Bitcoin attestation itself is checked by dropping the file and its .ots on
https://opentimestamps.org or with the `ots verify` command-line client.
"""
import hashlib, sys, pathlib

MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"
root = pathlib.Path(__file__).resolve().parent.parent
bad = 0
for ots in sorted(root.rglob("*.ots")):
    target = ots.with_suffix("")
    raw = ots.read_bytes()
    if not raw.startswith(MAGIC) or raw[len(MAGIC)] != 1 or raw[len(MAGIC) + 1] != 0x08:
        print(f"FAIL {ots.relative_to(root)}: unexpected header")
        bad += 1
        continue
    stamped = raw[len(MAGIC) + 2: len(MAGIC) + 34].hex()
    actual = hashlib.sha256(target.read_bytes()).hexdigest()
    ok = stamped == actual
    bad += not ok
    print(("OK   " if ok else "FAIL ") + f"{ots.relative_to(root)} -> {target.name}")
sys.exit(1 if bad else 0)
