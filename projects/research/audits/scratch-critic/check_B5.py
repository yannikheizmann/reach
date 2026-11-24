#!/usr/bin/env python3
"""CHUNK B5 — mechanical consistency check of P_BC_census -> counts.

Builds the expected counts table from the registration stated in chunk-B5.md
and diffs it against the observed JSON. Reports every mismatch with
pair, level, expected, observed. Also checks:
  * same-class pairs: counts[A>A]["fd"] == counts[A>A]["full"]
  * total number of class-pair keys == 24*24 == 576 (and keys are exactly
    the Cartesian product of the 24 classes, all well-formed).
"""

import json
import sys
from itertools import product

RESULTS = "/Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/results/results.json"

# ---------------------------------------------------------------- load JSON
with open(RESULTS) as f:
    data = json.load(f)

counts = data["P_BC_census"]["counts"]

# ------------------------------------------------- extract & validate classes
observed_keys = set(counts.keys())
classes = set()
for k in observed_keys:
    if not isinstance(k, str) or k.count(">") != 1:
        sys.exit(f"MALFORMED KEY: {k!r}")
    a, b = k.split(">")
    classes.add(a)
    classes.add(b)

classes = sorted(classes)
expected_keys = {f"{a}>{b}" for a, b in product(classes, repeat=2)}

key_set_errors = []
if len(classes) != 24:
    key_set_errors.append(f"class count = {len(classes)}, expected 24")
if observed_keys != expected_keys:
    missing = expected_keys - observed_keys
    extra = observed_keys - expected_keys
    if missing:
        key_set_errors.append(f"missing keys: {sorted(missing)}")
    if extra:
        key_set_errors.append(f"unexpected keys: {sorted(extra)}")
if len(counts) != 576:
    key_set_errors.append(f"total key count = {len(counts)}, expected 576")

# ---------------------------------------------- build the expected table
# default: (fd, full) = (0, 0) for every ordered pair
expected = {f"{a}>{b}": {"fd": 0, "full": 0} for a, b in product(classes, repeat=2)}

def set_both(a, b, n):
    expected[f"{a}>{b}"] = {"fd": n, "full": n}
    expected[f"{b}>{a}"] = {"fd": n, "full": n}

def set_fd(a, b, n):
    expected[f"{a}>{b}"]["fd"] = n
    expected[f"{b}>{a}"]["fd"] = n

# 1) SELF-COUNTS (same class, both levels equal to this number)
self_counts = {
    "CI": 2, "CIo": 2, "CIm": 2,
    "CIIa-int": 2, "CIIa-edge": 2,
    "CIIb-int": 2, "CIIb-edge": 2, "CIIb-edge0": 2, "CIIb-tilted": 2, "tilted-axis": 2,
    "CIII-int": 6, "CIII-edge": 6,
    "CIIIp-int": 6, "CIIIp-edge": 6,
    "CIIIo-int": 8, "CIIIo-edge": 8,
    "origin+": 12, "origin0": 16, "origin-": 12,
    "UC": 4, "R": 4, "ID": 2, "IL": 1, "X": 1,
}
for cls, n in self_counts.items():
    expected[f"{cls}>{cls}"] = {"fd": n, "full": n}

# 2) COMPLEMENT PAIRS (both directions, both levels)
set_both("CIII-int", "CIIIp-int", 6)
set_both("CIII-edge", "CIIIp-edge", 6)
set_both("origin+", "origin-", 12)

# 3) FD LEVEL EXTRA — cross-class, same FD-class ("strata merge")
fd_groups = [
    ({"CIIa-int", "CIIa-edge"}, 2),
    ({"CIIb-int", "CIIb-edge", "CIIb-edge0", "CIIb-tilted", "tilted-axis"}, 2),
    ({"CIII-int", "CIII-edge"}, 6),
    ({"CIIIo-int", "CIIIo-edge"}, 8),
    ({"CIIIp-int", "CIIIp-edge"}, 6),
]
for group, n in fd_groups:
    for a, b in product(sorted(group), repeat=2):
        if a != b:
            set_fd(a, b, n)

# 4) FD LEVEL EXTRA — C_III-family x C_III'-family, ALL cross pairs, both directions
fam_III = ["CIII-int", "CIII-edge"]      # C_III family
fam_IIIp = ["CIIIp-int", "CIIIp-edge"]   # C_III' family
for a, b in list(product(fam_III, fam_IIIp)) + list(product(fam_IIIp, fam_III)):
    set_fd(a, b, 6)

# ------------------------------------------------------------------ diff
mismatches = []
for key in sorted(expected_keys):
    exp = expected[key]
    obs = counts.get(key)
    if obs is None:
        mismatches.append((key, "fd", exp["fd"], "MISSING"))
        mismatches.append((key, "full", exp["full"], "MISSING"))
        continue
    for level in ("fd", "full"):
        if obs.get(level) != exp[level]:
            mismatches.append((key, level, exp[level], obs.get(level)))

# sanity: every value in the JSON is a dict with exactly 'fd' and 'full' ints
shape_errors = []
for key, val in counts.items():
    if not isinstance(val, dict) or set(val.keys()) != {"fd", "full"}:
        shape_errors.append(f"{key}: bad shape {val!r}")
    elif not all(isinstance(val[l], int) for l in ("fd", "full")):
        shape_errors.append(f"{key}: non-int values {val!r}")

# diagonal check: counts[A>A]["fd"] == counts[A>A]["full"]
diag_errors = []
for cls in classes:
    obs = counts.get(f"{cls}>{cls}")
    if obs is not None and obs["fd"] != obs["full"]:
        diag_errors.append(f"{cls}>{cls}: fd={obs['fd']} != full={obs['full']}")

# ------------------------------------------------------------------ report
print(f"classes ({len(classes)}): {classes}")
print(f"total keys: {len(counts)} (expected 576)")
print(f"key-set/shape errors: {len(key_set_errors)}")
for e in key_set_errors:
    print("  KEYSET:", e)
print(f"value-shape errors: {len(shape_errors)}")
for e in shape_errors:
    print("  SHAPE:", e)
print(f"diagonal fd==full violations: {len(diag_errors)}")
for e in diag_errors:
    print("  DIAG:", e)
print(f"count mismatches vs expected table: {len(mismatches)}")
for pair, level, exp, obs in mismatches:
    print(f"  MISMATCH pair={pair} level={level} expected={exp} observed={obs}")

ok = not (key_set_errors or shape_errors or diag_errors or mismatches)
print("VERDICT:", "PASS" if ok else "FAIL")
