"""MF-4 binary-T hunt, probe 1: the simplified cubic family.
The multiset {0,0,1,k} in position-order differences
D = (v2-v1, v3-v2, v4-v3) = (-k, 0, 1) forces (n2 cancels):
    k * n3 * (n2+n3) = n1 * (n1+n2)
Question: is this family SELECTIVE (T* grows with k in a
structured way -> a possible hardness seed) or PERMISSIVE
(T* small for all k -> hardness needs richer structure)?
Oracle: the second-handed anchor algorithm, exact."""
import importlib.util
from fractions import Fraction as F

_spec = importlib.util.spec_from_file_location(
    "mf4_p2_anchor_algo",
    "/Users/yannikheizmann/github/research/audits/mf4-p2-anchor-algo/"
    "mf4-p2-anchor-algo.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
feasible_anchor = _mod.feasible_anchor

print("[probe1] {0,0,1,k}: minimal span T* (bisect in [4, 60])")
results = []
for k in range(1, 41):
    vals = [F(0), F(0), F(1), F(k)]
    if not feasible_anchor(vals, 60):
        results.append((k, None))
        print(f"  k={k}: NOT feasible even at T=60", flush=True)
        continue
    lo, hi = 4, 60
    assert feasible_anchor(vals, hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible_anchor(vals, mid):
            hi = mid
        else:
            lo = mid + 1
    results.append((k, lo))
    print(f"  k={k}: T* = {lo}", flush=True)
infeasible = [k for k, t in results if t is None]
ts = [t for _, t in results if t is not None]
print(f"[probe1] infeasible@60: {infeasible}")
print(f"[probe1] T* distribution: min={min(ts)} max={max(ts)}")
print(f"[probe1] T*==4 (minimum-span) count: {sum(1 for t in ts if t == 4)}/{len(ts)}")
