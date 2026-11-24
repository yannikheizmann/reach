"""MF-4 binary-T hunt, probe 2: the AFFINE-vs-QUADRATIC DICHOTOMY.

Design-pass-2 question: are large minimal spans always
"affine-explained" (the p=1 gcd-walk: distinct values, T*_affine
= 1 + sum(sorted gaps)/gcd), or do GENUINELY QUADRATIC
large-span families exist (a != 0 at the minimal solution)?

If all large-T* instances are affine-explained, the binary-T
P-route gains evidence (affine structure is poly-decidable in
bit size). If genuinely-quadratic large spans exist, the
hardness direction stays alive with certified witnesses.

Targets: (1) the 18 absorption-probe counterexamples (feasible
at 18, not at 12); (2) {0,0,1,k} for prime k (repeated 0 makes
it affine-INFEASIBLE, yet T* = k+1 -- a candidate genuinely-
quadratic linear-span family).
Oracle: the second-handed anchor algorithm, extended to return
the realizing parabola + placement (exact)."""
import importlib.util
import math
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
bipartite_match = _mod.bipartite_match


def solve_anchor(multiset, T):
    """Like feasible_anchor but returns (a, b, c, pos_assignment) or None."""
    N = len(multiset)
    if T < N:
        return None
    if N <= 3:
        # any 3 values at positions 1..N: fit directly (sorted order)
        order = sorted(range(N), key=lambda i: multiset[i])
        # place in sorted order at 1..N -- always fits a quadratic
        pairs = [(k + 1, multiset[order[k]]) for k in range(N)]
        if N < 3:
            pairs = pairs + [(N + 1, multiset[order[0]])]  # deg; not used
        if len(pairs) < 3:
            return None
        a, b, c = fit_quad(pairs[:3])
        # verify all
        for t, v in pairs:
            if a * t * t + b * t + c != v:
                return None
        return a, b, c, {multiset[order[k]]: k + 1 for k in range(N)}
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
                # extract the actual matching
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

                ok = True
                for i in range(N):
                    if not aug(i, set()):
                        ok = False
                        break
                if ok:
                    assign = {}
                    for p, i in match.items():
                        assign[multiset[i]] = p
                    return a, b, c, assign
    return None


def t_star(vals, hi):
    lo = len(vals)
    assert _mod.feasible_anchor(vals, hi), f"infeasible at {hi}: {vals}"
    while lo < hi:
        mid = (lo + hi) // 2
        if _mod.feasible_anchor(vals, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def affine_t_star(vals):
    """Minimal affine span: distinct values only; sorted gaps / gcd."""
    vs = sorted(vals)
    if len(set(vs)) != len(vs):
        return None  # repeated value: affine-infeasible
    diffs = [vs[i + 1] - vs[i] for i in range(len(vs) - 1)]
    g = diffs[0]
    for d in diffs[1:]:
        g = F(math.gcd(g.numerator * d.denominator,
                       d.numerator * g.denominator),
              g.denominator * d.denominator)
    return 1 + sum(d / g for d in diffs)


def report(name, vals, hi):
    ts = t_star(vals, hi)
    sol = solve_anchor(vals, ts)
    a, b, c, assign = sol
    taf = affine_t_star(vals)
    kind = "QUADRATIC (a!=0)" if a != 0 else "AFFINE (a=0)"
    print(f"{name}: T*={ts}  {kind}  a={a}  T*_affine={taf}")
    print(f"   positions: {sorted((v, p) for v, p in assign.items())[:6]}")
    return ts, a, taf


# (1) the absorption counterexamples (feasible@18, not@12, from probe log)
counters = [
    [9, 18, 8, 3, 20], [18, 16, 2, 17], [5, 0, 14, 8, 6],
    [4, 21, 9, 22, 21], [16, 20, 15, 5, 4], [19, 4, 20, 3],
    [16, 12, 2, 14, 15],
]
print("[probe2] absorption counterexamples at their minimal spans:")
q_count = 0
for vals in counters:
    vs = [F(v) for v in vals]
    ts, a, taf = report(str(vals), vs, 18)
    if a != 0:
        q_count += 1
print(f"[probe2] genuinely quadratic: {q_count}/{len(counters)}")

# (2) {0,0,1,k} for primes: affine-INFEASIBLE (repeated 0), T* = k+1?
print("[probe2] {0,0,1,k} prime k (repeated value -> affine-infeasible):")
for k in [13, 17, 19, 23, 29, 31, 37]:
    vs = [F(0), F(0), F(1), F(k)]
    ts, a, taf = report(f"k={k}", vs, k + 2)
