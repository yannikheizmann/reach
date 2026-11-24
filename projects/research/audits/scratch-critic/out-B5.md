# CHUNK B5 — mechanical consistency check of the census counts block

- Target: `/Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/results/results.json`, object `P_BC_census -> counts`
- Checker script: `check_B5.py` (same directory; run with `python3`)
- Date: 2026-11-18
- Repo was not modified outside `audits/scratch-critic/`; no git commands were run.

## Method

A Python script builds the expected table for all 24x24 = 576 ordered
class-pair keys from the registration embedded in chunk-B5.md:

1. default `(fd, full) = (0, 0)` for every ordered pair;
2. self-counts on the diagonal (both levels), per the stated numbers
   (CI/CIo/CIm/CIIa-*/CIIb-*/tilted-axis = 2; CIII-*/CIIIp-* = 6;
   CIIIo-* = 8; origin+ = 12, origin0 = 16, origin- = 12;
   UC = R = 4, ID = 2, IL = X = 1);
3. complement pairs, both directions, both levels: CIII-int<->CIIIp-int = 6,
   CIII-edge<->CIIIp-edge = 6, origin+<->origin- = 12;
4. FD-level extras ("strata merge"): any cross-class ordered pair within
   {CIIa-int, CIIa-edge} = 2; within {CIIb-int, CIIb-edge, CIIb-edge0,
   CIIb-tilted, tilted-axis} = 2; within {CIII-int, CIII-edge} = 6;
   within {CIIIo-int, CIIIo-edge} = 8; within {CIIIp-int, CIIIp-edge} = 6;
5. FD-level extra cross-family rule: all ordered cross pairs between
   {CIII-int, CIII-edge} (C_III family) and {CIIIp-int, CIIIp-edge}
   (C_III' family), both directions = 6.

The script diffs observed vs expected for both levels of every key,
validates that the key set is exactly the Cartesian product of the 24
classes (576 keys, no malformed/duplicate/missing keys), validates each
value is a dict with integer `fd` and `full`, and checks
`counts[A>A]["fd"] == counts[A>A]["full"]` for all 24 same-class pairs.

## Script

```python
#!/usr/bin/env python3
"""CHUNK B5 - mechanical consistency check of P_BC_census -> counts."""

import json
import sys
from itertools import product

RESULTS = "/Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/results/results.json"

with open(RESULTS) as f:
    data = json.load(f)

counts = data["P_BC_census"]["counts"]

# extract & validate classes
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

# build expected table: default (fd, full) = (0, 0)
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

# 3) FD LEVEL EXTRA - cross-class, same FD-class ("strata merge")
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

# 4) FD LEVEL EXTRA - C_III-family x C_III'-family, ALL cross pairs, both dirs
fam_III = ["CIII-int", "CIII-edge"]
fam_IIIp = ["CIIIp-int", "CIIIp-edge"]
for a, b in list(product(fam_III, fam_IIIp)) + list(product(fam_IIIp, fam_III)):
    set_fd(a, b, 6)

# diff observed vs expected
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

shape_errors = []
for key, val in counts.items():
    if not isinstance(val, dict) or set(val.keys()) != {"fd", "full"}:
        shape_errors.append(f"{key}: bad shape {val!r}")
    elif not all(isinstance(val[l], int) for l in ("fd", "full")):
        shape_errors.append(f"{key}: non-int values {val!r}")

diag_errors = []
for cls in classes:
    obs = counts.get(f"{cls}>{cls}")
    if obs is not None and obs["fd"] != obs["full"]:
        diag_errors.append(f"{cls}>{cls}: fd={obs['fd']} != full={obs['full']}")

print(f"classes ({len(classes)}): {classes}")
print(f"total keys: {len(counts)} (expected 576)")
print(f"key-set/shape errors: {len(key_set_errors)}")
for e in key_set_errors: print("  KEYSET:", e)
print(f"value-shape errors: {len(shape_errors)}")
for e in shape_errors: print("  SHAPE:", e)
print(f"diagonal fd==full violations: {len(diag_errors)}")
for e in diag_errors: print("  DIAG:", e)
print(f"count mismatches vs expected table: {len(mismatches)}")
for pair, level, exp, obs in mismatches:
    print(f"  MISMATCH pair={pair} level={level} expected={exp} observed={obs}")

ok = not (key_set_errors or shape_errors or diag_errors or mismatches)
print("VERDICT:", "PASS" if ok else "FAIL")
```

## Output of the run

```
classes (24): ['CI', 'CIII-edge', 'CIII-int', 'CIIIo-edge', 'CIIIo-int', 'CIIIp-edge', 'CIIIp-int', 'CIIa-edge', 'CIIa-int', 'CIIb-edge', 'CIIb-edge0', 'CIIb-int', 'CIIb-tilted', 'CIm', 'CIo', 'ID', 'IL', 'R', 'UC', 'X', 'origin+', 'origin-', 'origin0', 'tilted-axis']
total keys: 576 (expected 576)
key-set/shape errors: 0
value-shape errors: 0
diagonal fd==full violations: 0
count mismatches vs expected table: 0
VERDICT: PASS
```

## Additional checks requested by the chunk

- Total number of class-pair keys: observed 576 = 24*24, and the key set
  is exactly the Cartesian product of the 24 classes (no missing,
  duplicate, malformed, or extra keys).
- Same-class pairs: `counts[A>A]["fd"] == counts[A>A]["full"]` holds for
  all 24 diagonal entries (0 violations).
- Note: the JSON's own `P_BC_census.same_class_set_equality_pass` /
  `n_bad` fields were not audited here (the chunk only asked for the
  count-level diagonal check), but the count-level check passes.

## Mismatch list

None. Every one of the 576 ordered class-pair keys matches the expected
table at both `fd` and `full` levels.

## Verdict

PASS
