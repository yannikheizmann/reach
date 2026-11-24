"""Verify the {0,1,D,D+1} candidate hard family for MF-4's
binary-T residue: construction says positions (1,2,D+1,D+2)
work (T = D+2); probe says not <= 8 for D >= 7. Question: what
IS the minimal span T*? Linear-in-D would give the binary-T
question genuine pseudo-poly content."""
import importlib.util
from fractions import Fraction as F

_spec = importlib.util.spec_from_file_location(
    "mf4_p2_anchor_algo",
    "/Users/yannikheizmann/github/research/audits/mf4-p2-anchor-algo/"
    "mf4-p2-anchor-algo.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
feasible_anchor = _mod.feasible_anchor

for D in [4, 5, 6, 7, 9, 11, 13, 17, 21, 25]:
    vals = [F(0), F(1), F(D), F(D + 1)]
    # construction check: T = D+2
    con_ok = feasible_anchor(vals, D + 2)
    # bisect T* in [4, D+2]
    lo, hi = 4, D + 2
    if not con_ok:
        print(f"D={D}: construction FAILED at T={D+2}")
        continue
    assert feasible_anchor(vals, hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible_anchor(vals, mid):
            hi = mid
        else:
            lo = mid + 1
    print(f"D={D}: T* = {lo}  (D+2 = {D+2}, ratio {lo/(D+2):.2f})",
          flush=True)
