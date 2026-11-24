#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_postrepair_column.py — the exp-044 PRE-LAUNCH AMENDMENT
step 1 (dated 2026-11-21, BEFORE any exp-044 run; see the exp-044
README's dated amendment layer).

INDEPENDENTLY re-verifies the committed POST-REPAIR AUTHORITATIVE
per-net func_key column
  experiments/exp-043-h007-decoration-gap/results/
  postrepair-func-column-exp043.json
against its TWO sources, per the assembly recipe (exp-043's dated
amendment layer; assemble_postrepair_column.py; provenance bfefeda
/ f8babd1 / bd98b15):

  - 9,581 byte-matched nets keep keys-fg-p1b.json's STORED func keys
    (the battery's ignoreg_matched stratum: emitted == stored under
    the repaired machinery);
  - 279 affected nets (gcorrupt 247 + sliver_corrupt 32) carry the
    λ97-EMITTED keys from battery-r1r3-cohort-results.json;
  - 140 sweep-skip nets carry the G-140 EMITTED keys (same JSON).

This lane rebuilds the column from the sources with its OWN code
(no import of the assembly script) and BYTE-COMPARES the result to
the committed file (raw bytes, not just parsed equality). F2 of
this lane: ANY divergence → STOP, record, report — the run does not
launch. Exact string comparison throughout; the only floats are the
declared descriptive H(func) census cross-checks (never a decision
path for the launch).

Also re-checks (same recipe, all fail-loud):
  247/32/140 unique + pairwise disjoint; nets 1..10000 covered;
  the 279 JSON 'stored' fields byte-match the file's stored keys;
  the file's null-func rows == the G-140 net set;
  all 10,000 keys 64-hex; emitted keys byte-match the JSON entries;
  9,581 + 279 + 140 == 10,000;
  the 9,860-survivor stratum reproduces the λ140-adjudicated D018
  rule-(ii) census numbers (H_func = 11.527527862565071,
  distinct = 7,923).
"""
import json
import math
import os
import re
import sys
from collections import Counter

R = "/Users/yannikheizmann/github/research"
FGP1B_KEYS = os.path.join(
    R, "experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json")
BATTERY = os.path.join(
    R, "experiments/exp-018-exact-rep-efficiency/"
       "battery-r1r3-cohort-results.json")
COMMITTED = os.path.join(
    R, "experiments/exp-043-h007-decoration-gap/results/"
       "postrepair-func-column-exp043.json")
HEX64 = re.compile(r"[0-9a-f]{64}")


def fail(msg):
    print("F2 RE-VERIFICATION FAILURE: %s" % msg)
    sys.exit(1)


def main():
    rows = json.load(open(FGP1B_KEYS))
    bat = json.load(open(BATTERY))
    gc, sc, g140 = bat["gcorrupt"], bat["sliver_corrupt"], bat["g140"]

    # ---- strata shape + disjointness + coverage ------------------
    if len(rows) != 10000 or {r["n"] for r in rows} != set(range(1, 10001)):
        fail("keys-fg-p1b.json must be exactly nets 1..10000")
    for name, entries, want in (("gcorrupt", gc, 247),
                                 ("sliver_corrupt", sc, 32),
                                 ("g140", g140, 140)):
        ns = [e["n"] for e in entries]
        if len(set(ns)) != len(ns) or len(ns) != want:
            fail("%s must be %d unique nets" % (name, want))
    if (set(e["n"] for e in gc) & set(e["n"] for e in sc) or
            set(e["n"] for e in gc) & set(e["n"] for e in g140) or
            set(e["n"] for e in sc) & set(e["n"] for e in g140)):
        fail("the three strata are not disjoint")

    by_n = {r["n"]: r for r in rows}
    affected = {e["n"]: e for e in gc + sc}
    g140_set = set(e["n"] for e in g140)

    # ---- the 279 JSON 'stored' == the file's stored func keys -----
    for e in gc + sc:
        if by_n[e["n"]]["func"] != e["stored"]:
            fail("net %d: JSON stored key != file func key" % e["n"])

    # ---- the file's null-func rows == the G-140 net set -----------
    nulls = sorted(r["n"] for r in rows if r["func"] is None)
    if nulls != sorted(g140_set):
        fail("file null-func rows != G-140 net set")

    # ---- REBUILD the column from the sources (own code) ----------
    rebuilt = []
    n_matched = n_gc = n_sc = n_g140 = 0
    for r in sorted(rows, key=lambda r: r["n"]):
        n = r["n"]
        if n in affected:
            k = affected[n]["func"]
            strat = "gcorrupt-emitted" if n in set(
                e["n"] for e in gc) else "sliver-emitted"
            if strat == "gcorrupt-emitted":
                n_gc += 1
            else:
                n_sc += 1
        elif n in g140_set:
            k = next(e["func"] for e in g140 if e["n"] == n)
            strat = "g140-emitted"
            n_g140 += 1
        else:
            k = r["func"]
            strat = "stored-matched"
            n_matched += 1
            if k is None:
                fail("net %d: stored-matched but func is None" % n)
        rebuilt.append({"n": n, "func": k, "stratum": strat})

    if (n_matched, n_gc, n_sc, n_g140) != (9581, 247, 32, 140):
        fail("stratum counts %r != (9581, 247, 32, 140)"
             % ((n_matched, n_gc, n_sc, n_g140),))
    if n_matched + n_gc + n_sc + n_g140 != 10000:
        fail("9581 + 279 + 140 != 10000")

    # ---- 64-hex + emitted keys byte-match the JSON entries --------
    out_map = {r["n"]: r["func"] for r in rebuilt}
    for r in rebuilt:
        if not HEX64.fullmatch(r["func"]):
            fail("net %d: key not 64-hex" % r["n"])
    for e in gc + sc:
        if out_map[e["n"]] != e["func"]:
            fail("net %d: emitted key != JSON entry byte-exact" % e["n"])
    for e in g140:
        if out_map[e["n"]] != e["func"]:
            fail("net %d: g140 key != JSON entry byte-exact" % e["n"])

    # ---- BYTE-COMPARE vs the committed column --------------------
    mine = json.dumps(rebuilt, indent=1).encode()
    with open(COMMITTED, "rb") as fh:
        theirs = fh.read()
    if mine != theirs:
        n_first = next((i for i in range(min(len(mine), len(theirs)))
                        if mine[i] != theirs[i]), None)
        fail("BYTE DIVERGENCE vs the committed column (sizes %d vs %d, "
             "first differing byte offset %r)"
             % (len(mine), len(theirs), n_first))
    committed = json.loads(theirs)
    if committed != rebuilt:
        fail("parsed-structure divergence despite byte equality "
             "(impossible — recorded for completeness)")
    strata_c = Counter(r["stratum"] for r in committed)
    print("BYTE-COMPARE: rebuilt column == committed column "
          "byte-for-byte (%d bytes); strata %s"
          % (len(mine), dict(strata_c)))

    # ---- descriptive census cross-checks (never a launch decision)
    def H(counter):
        tot = sum(counter.values())
        return -sum((c / tot) * math.log2(c / tot)
                    for c in counter.values())

    full = Counter(out_map.values())
    surv = Counter(out_map[n] for n in out_map if n not in g140_set)
    print("H(func) full-10,000: %.15f  distinct: %d"
          % (H(full), len(full)))
    print("H(func) 9,860-survivor stratum: %.15f  distinct: %d"
          "  (λ140-adjudicated: 11.527527862565071 / 7,923)"
          % (H(surv), len(surv)))
    if abs(H(surv) - 11.527527862565071) > 1e-12 or len(surv) != 7923:
        fail("9,860-stratum numbers do not reproduce the "
             "λ140-adjudicated D018 rule-(ii) census")

    print("F2 RE-VERIFICATION: ALL CHECKS PASS — the committed "
          "post-repair column is byte-identical to this lane's "
          "independent rebuild from its two sources.")


if __name__ == "__main__":
    main()
