#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble_postrepair_column.py — the exp-043 PRE-LAUNCH AMENDMENT
step 1 (dated 2026-11-21, BEFORE any exp-043 run; see the README's
dated amendment layer).

Assembles the POST-REPAIR AUTHORITATIVE per-net func_key column for
the frozen E-FD-027-d 10k ensemble, per the λ97 R1+R3 repair
(adjudicated bfefeda; second hand f8babd1):

  - 9,581 byte-matched nets: keys-fg-p1b.json's STORED func keys
    (the battery's ignoreg_matched stratum: emitted == stored under
    the repaired machinery);
  - 279 affected nets (gcorrupt 247 + sliver_corrupt 32): the λ97
    EMITTED keys from battery-r1r3-cohort-results.json;
  - 140 sweep-skip nets: the G-140 EMITTED keys (same JSON).

Deterministic, read-only inputs, exact string comparison (no floats
anywhere in a decision path). Writes a 10,000-row column file to
results/postrepair-func-column-exp043.json and FAILS LOUD (exit 1,
no output file) on any F0 condition:

  F0a: 9,581 + 279 + 140 != 10,000;
  F0b: any key not 64-hex;
  F0c: any emitted key != the battery JSON entry byte-exactly;
  F0d: strata not disjoint / file rows not covered exactly once;
  F0e: the 279 JSON 'stored' fields != the file's stored func keys;
  F0f: the file's null-func rows != the G-140 net set.

Also records (descriptive, printed): the column's H(func) over the
full 10,000 and over the 9,860 survivor stratum — the latter MUST
reproduce the λ140-adjudicated D018 rule-(ii) numbers byte-exactly
(H_func = 11.527527862565071, distinct = 7,923 over 9,860).
"""
import json
import math
import os
import re
import sys
from collections import Counter

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
FGP1B_KEYS = os.path.join(
    R, "experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json")
BATTERY = os.path.join(
    R, "experiments/exp-018-exact-rep-efficiency/"
       "battery-r1r3-cohort-results.json")
OUT_PATH = os.path.join(HERE, "results",
                        "postrepair-func-column-exp043.json")
HEX64 = re.compile(r"[0-9a-f]{64}")


def fail(msg):
    print("F0 ASSEMBLY FAILURE: %s" % msg)
    sys.exit(1)


def main():
    with open(FGP1B_KEYS) as fh:
        rows = json.load(fh)
    with open(BATTERY) as fh:
        bat = json.load(fh)
    gc = bat["gcorrupt"]
    sc = bat["sliver_corrupt"]
    g140 = bat["g140"]

    # ---- F0d: disjointness + coverage -------------------------------
    ns_gc = [e["n"] for e in gc]
    ns_sc = [e["n"] for e in sc]
    ns_140 = [e["n"] for e in g140]
    if not (len(set(ns_gc)) == len(ns_gc) == 247):
        fail("gcorrupt must be 247 unique nets")
    if not (len(set(ns_sc)) == len(ns_sc) == 32):
        fail("sliver_corrupt must be 32 unique nets")
    if not (len(set(ns_140)) == len(ns_140) == 140):
        fail("g140 must be 140 unique nets")
    if set(ns_gc) & set(ns_sc) or set(ns_gc) & set(ns_140) \
            or set(ns_sc) & set(ns_140):
        fail("the three strata are not disjoint")
    if len(rows) != 10000 or {r["n"] for r in rows} != set(range(1, 10001)):
        fail("keys-fg-p1b.json must be exactly nets 1..10000")

    by_n = {r["n"]: r for r in rows}
    affected = {e["n"]: e["func"] for e in gc + sc}
    g140_map = {e["n"]: e["func"] for e in g140}

    # ---- F0e: the 279 JSON 'stored' == the file's stored func keys --
    for e in gc + sc:
        if by_n[e["n"]]["func"] != e["stored"]:
            fail("net %d: JSON stored key != file func key" % e["n"])

    # ---- F0f: the file's null-func rows == the G-140 net set --------
    nulls = sorted(r["n"] for r in rows if r["func"] is None)
    if nulls != sorted(ns_140):
        fail("file null-func rows != G-140 net set")

    # ---- assemble ----------------------------------------------------
    col = []
    n_matched = 0
    for r in sorted(rows, key=lambda r: r["n"]):
        n = r["n"]
        if n in affected:
            k, strat = affected[n], "gcorrupt-emitted" \
                if n in set(ns_gc) else "sliver-emitted"
        elif n in g140_map:
            k, strat = g140_map[n], "g140-emitted"
        else:
            k, strat = r["func"], "stored-matched"
            n_matched += 1
        col.append({"n": n, "func": k, "stratum": strat})

    # ---- F0a: counts -------------------------------------------------
    if n_matched != 9581:
        fail("byte-matched stratum is %d, expected 9581" % n_matched)
    if len(col) != 10000:
        fail("column has %d rows, expected 10000" % len(col))
    if n_matched + len(affected) + len(g140_map) != 10000:
        fail("9581 + 279 + 140 != 10000")

    # ---- F0b/F0c: 64-hex + byte-exact emitted keys -------------------
    out_map = {r["n"]: r["func"] for r in col}
    for r in col:
        if not HEX64.fullmatch(r["func"]):
            fail("net %d: key not 64-hex" % r["n"])
    for e in gc + sc:
        if out_map[e["n"]] != e["func"]:
            fail("net %d: emitted key != JSON entry byte-exact" % e["n"])
    for e in g140:
        if out_map[e["n"]] != e["func"]:
            fail("net %d: g140 key != JSON entry byte-exact" % e["n"])

    # ---- descriptive cross-check vs the λ140-adjudicated census ------
    def H(counter):
        tot = sum(counter.values())
        return -sum((c / tot) * math.log2(c / tot)
                     for c in counter.values())

    full = Counter(out_map.values())
    surv = Counter(out_map[n] for n in out_map if n not in g140_map)
    print("column: 10,000 rows = %d stored-matched + %d gcorrupt-emitted"
          " + %d sliver-emitted + %d g140-emitted"
          % (n_matched, len(ns_gc), len(ns_sc), len(ns_140)))
    print("H(func) full-10,000: %.15f  distinct: %d"
          % (H(full), len(full)))
    print("H(func) 9,860-survivor stratum: %.15f  distinct: %d"
          "  (λ140-adjudicated: 11.527527862565071 / 7,923)"
          % (H(surv), len(surv)))
    if abs(H(surv) - 11.527527862565071) > 1e-12 or len(surv) != 7923:
        fail("9,860-stratum numbers do not reproduce the λ140-"
             "adjudicated D018 rule-(ii) census")

    # ---- write + re-read verify --------------------------------------
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w") as fh:
        json.dump(col, fh, indent=1)
    with open(OUT_PATH) as fh:
        back = json.load(fh)
    if len(back) != 10000:
        fail("re-read: not 10000 rows")
    for r in back:
        if r["func"] != out_map[r["n"]] or not HEX64.fullmatch(r["func"]):
            fail("re-read mismatch at net %d" % r["n"])
    print("wrote %s (10,000 rows, re-read byte-verified)" % OUT_PATH)


if __name__ == "__main__":
    main()
