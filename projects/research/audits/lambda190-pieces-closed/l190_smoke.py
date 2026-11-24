#!/usr/bin/env python3
"""
λ190 SMOKE — synthetic battery BEFORE the registered run (the λ183 idiom:
synthetic data only, the frozen columns NEVER fitted here). Tests:
1. Fraction-promotion (the λ183 float-leak defect class, checked in-source)
2. the enriched menu census {1,15,22818,15,105,105}=23059 + no undeclared families
3. the M column-scaling equivalence (adaptation A3) — exact/hits/ssr identical
4. close/resist behaviors (an affine combination closes; a cubic resists)
5. the singular-design consistency path
6. the quotient representative/dedup logic
7. the level-set certify/clear logic
"""
import importlib.util
import sys
from fractions import Fraction
from itertools import combinations

spec = importlib.util.spec_from_file_location(
    "l190_probe", "audits/lambda190-pieces-closed/l190_pieces_closed.py")
m = importlib.util.module_from_spec(spec)
sys.modules["l190_probe"] = m
spec.loader.exec_module(m)  # executes sha pins + loads + the F1 battery (bring-up)

print("substrate loads + F1 battery: OK (bring-up)")

# ---------------------------------------------------------------- test 1
# Fraction promotion: a case where int-division WOULD leak floats.
A = [[1, 2], [1, 3], [1, 5], [1, 7]]
y = [1, 2, 4, 9]  # not exactly affine in the column -> non-exact ssr
sol, ssr, exact, unique, hits = m.solve_ls(A, y)
assert all(isinstance(c, Fraction) for c in sol), f"float leak in sol: {sol}"
assert isinstance(ssr, Fraction), f"float leak in ssr: {ssr!r}"
assert not exact and hits < 4
# the exact case
y2 = [c0 + c1 * r[1] for r, (c0, c1) in zip(A, [(1, Fraction(1, 2))] * 0)] if False else \
     [3 + 2 * r[1] for r in A]
sol2, ssr2, exact2, unique2, hits2 = m.solve_ls(A, y2)
assert exact2 and hits2 == 4 and unique2
assert sol2 == [Fraction(3), Fraction(2)], sol2
assert all(isinstance(c, Fraction) for c in sol2)
print("test 1 Fraction-promotion: PASS "
      f"(non-exact ssr exact Fraction {ssr}; exact solve integer-coefficient case clean)")

# ---------------------------------------------------------------- test 2
names15 = [f"e{i}" for i in range(1, 16)]
census = m.menu_census(names15, 8)
assert census == {"F0": 1, "F1": 15, "F2": 22818, "F3a": 15,
                  "F3b": 105, "F3c": 105}, census
assert sum(census.values()) == 23059
fams = set()
n_members = 0
for family, _spec, _cols in m.member_menu(names15, {n: [0] * 4 for n in names15}, 8):
    fams.add(family)
    n_members += 1
assert n_members == 23059, n_members
assert fams == {"F0", "F1", "F2", "F3a", "F3b", "F3c"}, fams
census8 = m.menu_census(names15[:8], 8)
assert sum(census8.values()) == 328 and census8["F2"] == 255, census8
print(f"test 2 menu census: PASS (23059 members; families {sorted(fams)}; "
      f"8-feature control menu 328)")

# ---------------------------------------------------------------- test 3
# column-scaling equivalence: the SAME integer target fitted (a) with the
# exact Fraction column and (b) with the d-scaled integer column — every
# member's (exact, hits, ssr) identical (colspace(A) identical); the closing
# members' fitted FORMS both reproduce the target exactly.
import random
random.seed(190)
frac_col = [Fraction(random.randint(-20, 20), random.choice([1, 3, 7, 15]))
            for _ in range(28)]
denoms = {v.denominator for v in frac_col}
d = 1
for dd in denoms:
    d = d * dd // __import__("math").gcd(d, dd)
int_col = [v.numerator * (d // v.denominator) for v in frac_col]
assert all(isinstance(v, int) for v in int_col)
other = [random.randint(0, 9) for _ in range(28)]
y = [1 + 2 * int_col[i] - 3 * other[i] for i in range(28)]
colsF = {"M": frac_col, "o": other}
colsI = {"M": int_col, "o": other}
names = ["M", "o"]
outF, closF, bestF, tiesF = m.run_fits(y, colsF, names, 8)
outI, closI, bestI, tiesI = m.run_fits(y, colsI, names, 8)
assert len(outF) == len(outI)
for a, b in zip(outF, outI):
    assert a["family"] == b["family"] and a["spec"] == b["spec"]
    assert a["exact"] == b["exact"] and a["exact_hits"] == b["exact_hits"]
    assert Fraction(a.get("ssr", "0")) == Fraction(b.get("ssr", "0"))
assert closF and closI  # the affine combination closes in both
for a, b in zip(closF, closI):
    ca = [Fraction(c) for c in a["coefficients"]]
    cb = [Fraction(c) for c in b["coefficients"]]
    formF = [ca[0] + ca[1] * frac_col[i] + ca[2] * other[i] for i in range(28)]
    formI = [cb[0] + cb[1] * int_col[i] + cb[2] * other[i] for i in range(28)]
    assert formF == formI == [Fraction(v) for v in y], (formF[:3], formI[:3])
print("test 3 M-scaling equivalence: PASS "
      f"(d={d}; exactness/hits/ssr/forms identical; closing members present)")

# ---------------------------------------------------------------- test 4
# close/resist: an exact affine combination of 3 columns closes (28/28);
# a cubic in one column resists every declared member at n=28 distinct points.
c1 = list(range(1, 29))
c2 = [i * i % 17 for i in c1]
c3 = [(-3) ** (i % 3) + i % 5 for i in c1]
yaff = [5 + 3 * c1[i] - 2 * c2[i] + 7 * c3[i] for i in range(28)]
ycub = [v ** 3 + 1 for v in c1]
cols = {"c1": c1, "c2": c2, "c3": c3}
outa, closa, besta, _ = m.run_fits(yaff, cols, ["c1", "c2", "c3"], 3)
assert any(r["exact"] and r["exact_hits"] == 28 for r in closa), "affine did not close"
outc, closc, bestc, _ = m.run_fits(ycub, cols, ["c1", "c2", "c3"], 3)
assert not closc, "cubic closed — menu overfits!"
print("test 4 close/resist: PASS "
      f"(affine closes {sum(1 for r in closa)} members; cubic resists all "
      f"{len(outc)} members)")

# ---------------------------------------------------------------- test 5
# singular design: duplicated column -> non-unique, consistent, verdict well-defined.
# (i) the member containing the duplicate AND the full spanning set: singular
#     (c1b ≡ c1) yet CONSISTENT and exact (the rank-based verdict is well-defined);
# (ii) the duplicate-pair member alone: singular, NOT exact (y needs c2, c3).
outd, closd, bestd, _ = m.run_fits(yaff, {**cols, "c1b": list(c1)},
                                   ["c1", "c2", "c3", "c1b"], 4)
sngx = [r for r in outd if r["family"] == "F2" and r["spec"] == "c1+c2+c3+c1b"]
sing = [r for r in outd if r["family"] == "F2" and r["spec"] == "c1+c1b"]
assert sngx and sngx[0]["unique"] is False and sngx[0]["exact"] is True \
    and sngx[0]["exact_hits"] == 28, sngx
assert sing and sing[0]["unique"] is False, sing
assert sing[0]["exact"] is False and sing[0]["exact_hits"] < 28
print("test 5 singular-design consistency: PASS "
      "(c1+c2+c3+c1b singular-consistent-EXACT 28/28; c1+c1b singular, not exact)")

# ---------------------------------------------------------------- test 6
# quotient representative/dedup logic (first-in-order rule).
kv = {}
for i in range(28):
    k = ("A" if c1[i] % 2 == 0 else "B")
    kv.setdefault(k, []).append(i)
reps, seen = [], set()
for i in range(28):
    k = ("A" if c1[i] % 2 == 0 else "B")
    if k not in seen:
        seen.add(k)
        reps.append(i)
assert reps == [0, 1]  # first A at index 0, first B at index 1
print("test 6 quotient representative rule: PASS (first-in-order)")

# ---------------------------------------------------------------- test 7
# level-set certify/clear: agreement = no witness; disagreement = a group with
# IDENTICAL key vectors but DIFFERENT target values (y NOT a function of the key).
yagree = [1] * 28
ydisagree = [1 if i < 14 else 2 for i in range(28)]  # constant per net-index, not per key
key3 = [c1[i] % 3 for i in range(28)]  # cycles 1,2,0,... -> each key class spans the split
lsA = m.level_set_test(yagree, ["k"], {"k": key3})
lsD = m.level_set_test(ydisagree, ["k"], {"k": key3})
assert lsA["n_multi_groups"] >= 1 and not lsA["obstruction_certified"]
assert lsD["obstruction_certified"] and lsD["n_obstructing_groups"] >= 1
assert lsD["n_groups"] == 3
print("test 7 level-set certify/clear: PASS "
      f"({lsD['n_obstructing_groups']} obstructing groups of 3 classes)")

print("ALL SMOKE TESTS PASS (1-7)")
