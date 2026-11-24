"""MF-4 open residue probe: the p=2 SPAN-ABSORPTION question.
Plain-language: "when values CAN sit exactly on a quadratic at
integer positions, can the positions always be chosen SHORT
(independent of how big the values are)?"

If YES (small-T absorption): the index axis of the exact
description costs O(log N) bits for p>=2 -- a frontier-map law.
If a counterexample exists (feasible only at large T): the
binary-T minimal-span question has real content.

Oracle: the second-handed determining-anchor algorithm
(audits/mf4-p2-anchor-algo/mf4-p2-anchor-algo.py), exact.
"""
import sys
import importlib.util
from fractions import Fraction as F

_spec = importlib.util.spec_from_file_location(
    "mf4_p2_anchor_algo",
    "/Users/yannikheizmann/github/research/audits/mf4-p2-anchor-algo/"
    "mf4-p2-anchor-algo.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
feasible_anchor = _mod.feasible_anchor


def t_star_at_most(multiset, T):
    return feasible_anchor(multiset, T)


def main():
    print("[absorption-probe] families with large spreads:")
    fam_ok = fam_fail = 0
    for D in [1, 2, 3, 5, 7, 11, 13, 40, 97, 100, 101, 997, 10**4]:
        cases = [
            ([F(0), F(0), F(D), F(D)], 5, "{0,0,D,D}"),
            ([F(0), F(D), F(2 * D), F(3 * D)], 5, "{0,D,2D,3D}"),
            ([F(0), F(1), F(D), F(D + 1)], 8, "{0,1,D,D+1}"),
            ([F(0), F(0), F(D), F(D + 1)], 8, "{0,0,D,D+1}"),
            ([F(0), F(D), F(D), F(2 * D)], 8, "{0,D,D,2D}"),
            ([F(0), F(0), F(D), F(D), F(2 * D)], 10, "{0,0,D,D,2D}"),
            ([F(0), F(0), F(D), F(D), F(D + 1)], 10,
             "{0,0,D,D,D+1}"),
        ]
        for vals, T, name in cases:
            r = t_star_at_most(vals, T)
            if r:
                fam_ok += 1
            else:
                fam_fail += 1
                print(f"  NOT<=T{T}: {name} D={D}")

    print("[absorption-probe] random adversarial sweep "
          "(feasible at 18 but not at 12?):")
    import random
    random.seed(777)
    counter = []
    feas_small = infeas_both = 0
    n_done = 0
    for _ in range(120):
        N = random.choice([4, 5])
        vals = [F(random.randint(0, 25)) for _ in range(N)]
        if max(vals.count(v) for v in set(vals)) > 2:
            continue
        n_done += 1
        at12 = feasible_anchor(vals, 12)
        if at12:
            feas_small += 1
            continue
        at18 = feasible_anchor(vals, 18)
        if at18:
            counter.append(vals)
        else:
            infeas_both += 1
    print(f"  instances={n_done} feasible@12={feas_small} "
          f"infeas@both={infeas_both} COUNTEREXAMPLES={len(counter)}")
    for c in counter[:10]:
        print("   counter:", [str(v) for v in c])
    print(f"[absorption-probe] families: {fam_ok} absorbed, "
          f"{fam_fail} not at the tried T")


if __name__ == "__main__":
    main()
