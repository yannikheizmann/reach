#!/usr/bin/env python3
"""λ183 bring-up smoke (synthetic, kill-grade for the machinery itself).

Importing l183_pipeline_cost_key executes ONLY the L0 layer (sha pins, frozen
joins, F1 battery) — main() is guarded.  This smoke then exercises solve_ls /
member_menu / level_set_test on SYNTHETIC data only: no frozen column is ever
fitted here.  Any assertion failure = the machinery is broken and the
registered run must not proceed.
"""
import sys

sys.path.insert(0, "audits/lambda183-pipeline-cost-key")
import l183_pipeline_cost_key as P  # noqa: E402 (runs L0: pins + F1 battery)

from itertools import combinations  # noqa: E402

FAIL = []

# ---- 1. solve_ls: exact affine hit ------------------------------------------
x = [1, 2, 3, 4, 5, 6, 7, 8]
y = [3 + 2 * v for v in x]  # y = 3 + 2x exactly
sol, ssr, exact, unique, hits = P.solve_ls([[1, v] for v in x], y)
assert exact and hits == 8 and ssr == 0 and unique, (exact, hits, ssr, unique)
assert sol == [P.Fraction(3), P.Fraction(2)], sol
assert all(isinstance(c, P.Fraction) for c in sol), [type(c) for c in sol]  # NO float leak
print("1. exact affine hit            OK  sol=3+2x  hits=8/8 (Fractions)")

# ---- 2. solve_ls: non-exact -> ssr > 0 in Fractions --------------------------
y2 = [3 + 2 * v + (1 if v == 4 else 0) for v in x]
sol2, ssr2, exact2, unique2, hits2 = P.solve_ls([[1, v] for v in x], y2)
# a one-off bump must break exactness: ssr > 0, in exact Fractions, no full hit row
assert not exact2 and isinstance(ssr2, P.Fraction) and ssr2 > 0 and hits2 < 8, \
    (exact2, ssr2, hits2)
# independent definition check: recompute residuals from the returned solution
preds = [sol2[0] + sol2[1] * v for v in x]
assert sum(P.Fraction(y2[i]) - preds[i] for i in range(8)) == 0  # LS orthogonality
ssr_check = sum((P.Fraction(y2[i]) - preds[i]) ** 2 for i in range(8))
assert ssr_check == ssr2, (ssr_check, ssr2)
print(f"2. non-exact, exact Fractions   OK  ssr={ssr2}  hits={hits2}/8")

# ---- 3. solve_ls: singular (duplicated column) design stays consistent -------
y3 = [5 * v for v in x]
sol3, ssr3, exact3, unique3, hits3 = P.solve_ls([[1, v, v] for v in x], y3)
assert exact3 and hits3 == 8 and not unique3, (exact3, unique3)
print("3. singular design consistent  OK  exact, not unique")

# ---- 4. solve_ls: constant target via intercept only -------------------------
y4 = [17] * 8
sol4, ssr4, exact4, _, hits4 = P.solve_ls([[1, v] for v in x], y4)
assert exact4 and hits4 == 8 and sol4 == [P.Fraction(17), P.Fraction(0)], sol4
print("4. constant via intercept      OK")

# ---- 5. member_menu: the declared 328 members, family census -----------------
feats = {f"k{i}": [j + i for j in range(8)] for i in range(8)}
names = [f"k{i}" for i in range(8)]
menu = list(P.member_menu(names, feats))
census = {}
for fam, _, _ in menu:
    census[fam] = census.get(fam, 0) + 1
assert len(menu) == 328, len(menu)
assert census == {"F0": 1, "F1": 8, "F2": 255, "F3a": 8, "F3b": 28, "F3c": 28}, census
# F2 subset census: C(8,s) for s=1..8
f2_sizes = {}
for fam, spec, _ in menu:
    if fam == "F2":
        f2_sizes[len(spec.split("+"))] = f2_sizes.get(len(spec.split("+")), 0) + 1
assert f2_sizes == {s: len(list(combinations(names, s))) for s in range(1, 9)}, f2_sizes
print(f"5. member_menu census          OK  {census}  total 328")

# ---- 6. member_menu: no family outside the declaration (F2 guard) -------------
assert set(census) == {"F0", "F1", "F2", "F3a", "F3b", "F3c"}, census
print("6. no undeclared family        OK")

# ---- 7. run_fits end-to-end on synthetic data --------------------------------
tgt = [2 + 3 * feats["k0"][i] - feats["k3"][i] for i in range(8)]
allr, closing, fam_best = P.run_fits(tgt, feats, names, store_all=False)
assert closing, "synthetic target must close (F2 subset {k0,k3})"
assert any(r["family"] == "F2" and set(r["spec"].split("+")) == {"k0", "k3"}
           for r in closing), [r["spec"] for r in closing]
# and a target no declared member can close:
tgt_bad = [2 + 3 * feats["k0"][i] ** 3 for i in range(8)]  # cubic, outside menu
allr2, closing2, _ = P.run_fits(tgt_bad, feats, names, store_all=False)
assert not closing2, "cubic must resist the whole declared menu"
print("7. run_fits close/resist       OK  (F2 {k0,k3} closes; cubic resists)")

# ---- 8. level_set_test: obstruction certified --------------------------------
feat_ob = {"a": [1, 1, 2], "b": [5, 5, 7]}
ls = P.level_set_test([10, 20, 30], ["a", "b"], feat_ob)
assert ls["obstruction_certified"] and ls["n_multi_groups"] == 1, ls
ls2 = P.level_set_test([10, 10, 30], ["a", "b"], feat_ob)
assert not ls2["obstruction_certified"], ls2
print("8. level_set obstruction       OK  (certified / cleared)")

print("\nL0 layer also passed inside import (sha pins + F1 battery, 28/28).")
print("SMOKE PASS — machinery certified; registered run may proceed.")
