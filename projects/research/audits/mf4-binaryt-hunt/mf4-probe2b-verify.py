"""MF-4 binary-T hunt, probe 2b: VERIFY the extracted minimal
solutions in full (the probe-2 printer collapsed repeated values
in a value-keyed dict, losing a position; hand-reconstruction of
k=19 against a=1/14 looked inconsistent). This probe prints the
COMPLETE position->value map and re-verifies g at every position
(exact rational arithmetic), plus multiset equality. The T*
bisections came from the trusted second-handed oracle and are
not in question; only the solution extraction needs checking."""
import importlib.util
from fractions import Fraction as F
from itertools import combinations, permutations

_spec = importlib.util.spec_from_file_location(
    "mf4_p2_anchor_algo",
    "/Users/yannikheizmann/github/research/audits/mf4-p2-anchor-algo/"
    "mf4-p2-anchor-algo.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
fit_quad = _mod.fit_quad
candidates = _mod.candidates


def solve_anchor_full(multiset, T):
    """Return (a, b, c, placement) with placement = list of
    (position, value) covering every copy, or None. Verifies g
    at every position and multiset equality before returning."""
    N = len(multiset)
    if T < N:
        return None
    idx3 = list(combinations(range(N), 3))
    pos3 = list(combinations(range(1, T + 1), 3))
    for ci in idx3:
        for tp in pos3:
            for perm in permutations(range(3)):
                pairs = [(tp[k], multiset[ci[perm[k]]]) for k in range(3)]
                a, b, c = fit_quad(pairs)
                cands = [candidates(a, b, c, v, T) for v in multiset]
                if any(len(x) == 0 for x in cands):
                    continue
                match = {}

                def aug(i, seen):
                    for p in cands[i]:
                        if p in seen:
                            continue
                        seen.add(p)
                        if p not in match or aug(match[p], seen):
                            match[p] = i
                            return True
                    return False

                ok = all(aug(i, set()) for i in range(N))
                if not ok:
                    continue
                placement = [(p, multiset[i]) for p, i in match.items()]
                # VERIFY: g at every position, exact
                for p, v in placement:
                    if a * p * p + b * p + c != v:
                        ok = False
                        break
                if not ok:
                    print("  !! g-verification FAILED for anchor", pairs)
                    continue
                # VERIFY: multiset equality
                placed = sorted(v for _, v in placement)
                if placed != sorted(multiset):
                    print("  !! multiset mismatch")
                    continue
                # VERIFY: distinct positions
                ps = [p for p, _ in placement]
                if len(set(ps)) != N:
                    print("  !! duplicate positions")
                    continue
                return a, b, c, sorted(placement)
    return None


def t_star(vals, hi):
    lo = len(vals)
    assert _mod.feasible_anchor(vals, hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if _mod.feasible_anchor(vals, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


print("[probe2b] {0,0,1,k} minimal solutions, FULLY VERIFIED:")
for k in [13, 17, 19, 23, 29, 31, 37]:
    vals = [F(0), F(0), F(1), F(k)]
    ts = t_star(vals, k + 2)
    sol = solve_anchor_full(vals, ts)
    if sol is None:
        print(f"k={k}: T*={ts} but NO consistent solution extracted!")
        continue
    a, b, c, placement = sol
    print(f"k={k}: T*={ts}  a={a}  placement(pos,val)={placement}")
    # the universal sqrt(k) lower bound check
    import math
    lb = math.isqrt(k) + 1
    assert ts >= lb, f"sqrt lower bound violated: {ts} < {lb} for k={k}"

print("[probe2b] the universal sqrt(k)+1 lower bound holds on all above.")
