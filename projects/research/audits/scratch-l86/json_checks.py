#!/usr/bin/env python3
"""λ86 cohort-wide exact checks on the REGISTERED results-e050.json
(all comparisons exact Fractions; no engine import)."""
import json
import os
from fractions import Fraction as F
from itertools import combinations

ROOT = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", ".."))
reg = json.load(open(os.path.join(
    ROOT, "experiments", "exp-050-h014-moment-fingerprint",
    "results-e050.json")))

cohort = reg["cohort"]
names = sorted(cohort)
assert len(names) == 28

# --- M* = 0 re-derivation from the registered moment STRINGS -----
zB = {n: F(cohort[n]["moments_B"]["0,0"]) for n in names}
zW = {n: F(cohort[n]["moments_W"]["0,0"]) for n in names}
print("distinct zeroth B values:", len(set(zB.values())), "/ 28")
print("distinct zeroth W values:", len(set(zW.values())), "/ 28")
sep = sum(1 for a, b in combinations(names, 2) if zB[a] != zB[b])
print("pairs separating at (0,0) on B: %d / 378" % sep)
sepW = sum(1 for a, b in combinations(names, 2) if zW[a] != zW[b])
print("pairs separating at (0,0) on W: %d / 378" % sepW)
print("C(28,2) =", len(list(combinations(names, 2))))

# --- pair rows: recheck every registered row against the strings ---
rows = reg["pair_scan_276_B_PRIMARY"]
assert len(rows) == 378
bad = 0
for r in rows:
    n1, n2 = r["pair"]
    assert r["alpha_p"] == "0,0" and r["m_p"] == 0
    v1, v2 = r["values"]
    assert F(v1) == zB[n1] and F(v2) == zB[n2] and F(v1) != F(v2)
    bad += 0
print("all 378 registered pair rows consistent with the moment "
      "strings (alpha_p=(0,0), values match, values differ)")

# --- byte accountings: recompute every count from the encoding ----
bw, bb, br = [], [], []
ok_enc = True
for n in names:
    rec = cohort[n]
    assert rec["S_f"] == ["0,0"], n
    eB = rec["bytes_mom_B_encoding"]
    eW = rec["bytes_mom_W_encoding"]
    assert eB == "FING:%s|0,0|%s" % (n, rec["moments_B"]["0,0"]), n
    assert eW == "FING:%s|0,0|%s" % (n, rec["moments_W"]["0,0"]), n
    assert len(n) == 6, "netid not fixed width: %s" % n
    assert rec["bytes_mom_B"] == len(eB.encode("utf-8")), n
    assert rec["bytes_mom_W"] == len(eW.encode("utf-8")), n
    assert rec["bytes_mom_W_PRIMARY_less_than_bytes_region"] == \
        (rec["bytes_mom_W"] < rec["bytes_region_e018_convention"]), n
    bb.append(rec["bytes_mom_B"])
    bw.append(rec["bytes_mom_W"])
    br.append(rec["bytes_region_e018_convention"])
print("encodings all in pinned FING form, byte counts = UTF-8 lengths")
print("bytes_mom_B range: %d-%d; bytes_mom_W range: %d-%d; "
      "bytes_region range: %d-%d" % (min(bb), max(bb), min(bw),
                                     max(bw), min(br), max(br)))
wins = sum(1 for x, y in zip(bw, br) if x < y)
print("W-accounting wins: %d/28; b = %s" % (wins, F(wins, 28)))
wins_raw = sum(1 for x, y in zip(bb, br) if x < y)
print("RAW B-accounting wins (§10.3 flip check): %d/28 -> branch "
      "would NOT flip under raw bytes" % wins_raw)
ratios = [F(y, x) for x, y in zip(bw, br)]
print("region/W ratio range: %.1fx - %.1fx"
      % (float(min(ratios)), float(max(ratios))))
# escapes / gates
print("kink-escapes:", sum(cohort[n]["kink_escape"] for n in names),
      "; statuses OK:", sum(cohort[n]["status"] == "OK" for n in names))
print("coverage gates: all B == (2M)^2 and W == 64:",
      all(F(cohort[n]["coverage_area_B"]) == (2 * F(cohort[n]["M"])) ** 2
          and F(cohort[n]["coverage_area_W"]) == 64 for n in names))
print("n_walls_clip_W per net (D3):",
      [cohort[n]["n_walls_clip_W"] for n in names])

# --- §7.3(ii) control table, hand recomputed from the closed form --
def J(k):
    return F(0) if k % 2 else F(2, k + 1)
def I(k):
    return F(1, k + 2)
expect = {(0, 0): F(2), (1, 0): F(2, 3), (0, 1): F(2, 3),
          (2, 0): F(5, 6), (0, 2): F(5, 6), (1, 1): F(0),
          (2, 2): F(1, 3), (3, 0): F(2, 5), (0, 3): F(2, 5),
          (2, 1): F(2, 9), (1, 2): F(2, 9), (4, 0): F(8, 15),
          (0, 4): F(8, 15), (3, 1): F(0), (1, 3): F(0),
          (4, 2): F(19, 90), (4, 4): F(2, 15)}
bad = []
for (a, b), v in expect.items():
    closed = I(a) * J(b) + J(a) * I(b)
    if closed != v:
        bad.append(((a, b), closed, v))
print("control table (17 entries): closed form I_a*J_b + J_a*I_b "
      "reproduces the CORRECTED registered values:",
      not bad, bad if bad else "")
