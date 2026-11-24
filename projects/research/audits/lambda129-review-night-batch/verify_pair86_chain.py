#!/usr/bin/env python3
"""λ129 FIRST-HAND RE-VERIFICATION (most-wanted target): the λ123 pair-86
chain, re-derived via the lane's deterministic d_bridge and verified with
λ129's OWN independent exact evaluator (no rc.f_eval / rc.verify_chain used).

Targets (λ123 adjudication item 2):
  - 12 steps, f-preserving on [-2,2]^2 at step 1/8 (1089 points per step)
  - endpoints anchor to the actual pair nets (223, 1169): 0 mismatches
  - the D-step's off-box kill exact (unit 1 -> (0,1), b'=-3: wall y=3,
    z1 = y-3 <= -1 < 0 throughout the box)

Read-only: imports rowdir_census (sys.dont_write_bytecode=True), writes
nothing outside stdout. Seconds-scale (a single pair's bridge).
"""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, "/Users/yannikheizmann/github/research/audits/lambda123-row-direction")
from fractions import Fraction as F

import rowdir_census as rc

R = "/Users/yannikheizmann/github/research"

# ---- λ129's OWN exact evaluator (fresh code; shares nothing with the lane) ----
def f_mine(p, x, y):
    W1, b1, W2, b2, outw = p
    h = [max(F(0), W1[k][0]*x + W1[k][1]*y + b1[k]) for k in range(2)]
    g = [max(F(0), W2[j][0]*h[0] + W2[j][1]*h[1] + b2[j]) for j in range(2)]
    return outw[0]*g[0] + outw[1]*g[1]

def my_deser(s):
    def conv(o):
        if isinstance(o, list):
            return [conv(t) for t in o]
        return F(str(o))
    return tuple(conv(json.loads(s)))

def grid_pts():
    axis = [F(k, 8) for k in range(-16, 17)]   # -2 .. 2 step 1/8 -> 33 values
    assert len(axis) == 33
    return [(x, y) for x in axis for y in axis]  # 1089 points

def mism(p, q, pts, boxcheck=None):
    return sum(1 for (x, y) in pts if f_mine(p, x, y) != f_mine(q, x, y))

def main():
    pa = rc.build_params_of("frozen-sub", 223)
    pb = rc.build_params_of("frozen-sub", 1169)
    found, chain, info = rc.d_bridge(pa, pb, "2")
    print(f"d_bridge(pair 86, tier 2): found={found} chain_len={len(chain) if chain else 0} "
          f"d_steps={sum(1 for s in chain if s['t']=='D') if chain else '-'} "
          f"r_steps={sum(1 for s in chain if s['t']=='R') if chain else '-'}")
    print("bridge info:", {k: info[k] for k in ("admission_checks","canon_calls","d_admitted","d_rejects")})

    pts = grid_pts()
    assert len(pts) == 33*33 == 1089

    # contiguity + per-step f-preservation with MY OWN evaluator
    total_mism = 0
    for k, s in enumerate(chain, 1):
        b = my_deser(s["b"]); a = my_deser(s["a"])
        # contiguity first-hand (serialized strings must chain exactly)
        if k > 1:
            assert chain[k-2]["a"] == s["b"], f"contiguity fail at step {k}"
        m = mism(b, a, pts)
        total_mism += m
        print(f"  step {k:2d} [{s['t']:>5}] {s['desc'][:60]:60s} f-mismatches on 1089 pts: {m}")
    print(f"TOTAL f-mismatches over all {len(chain)} steps x 1089 points: {total_mism}")

    # endpoint anchoring: chain[0].b == net223, chain[-1].a == net1169
    n223 = pa; n1169 = pb
    m1 = mism(my_deser(chain[0]["b"]), n223, pts)
    m2 = mism(my_deser(chain[-1]["a"]), n1169, pts)
    print(f"endpoint anchor: f(step1.b) vs net223 mismatches: {m1}; "
          f"f(step12.a) vs net1169 mismatches: {m2}")

    # the D-step's off-box kill, verified exactly
    dsteps = [s for s in chain if s["t"] == "D"]
    for s in dsteps:
        b = my_deser(s["b"]); a = my_deser(s["a"])
        unit = s["unit"]
        print(f"D-step: {s['desc']}")
        print(f"  before W1[{unit}]={b[0][unit]}, b1[{unit}]={b[1][unit]}; "
              f"after W1[{unit}]={a[0][unit]}, b1[{unit}]={a[1][unit]}")
        row, bias = a[0][unit], a[1][unit]
        # unit contribution pre-activation z1(x,y) = row . (x,y) + bias on the box
        zmax = max(row[0]*x + row[1]*y + bias for (x, y) in pts)
        print(f"  after-state z1 max over the box = {zmax} (claim: <= -1 < 0 → dead on box)")
        # only unit `unit` changed?
        others_same = all(
            my_deser(s["b"])[t] == a[t]
            for tidx, t in enumerate(("W1", "b1", "W2", "b2", "outw"))
            for tidx2 in []  # placeholder
        ) if False else None
        # simpler: compare all params except the edited row/bias
        b_all = my_deser(s["b"]); a_all = a
        diff = []
        for name, bi, ai in zip(("W1","b1","W2","b2","outw"), b_all, a_all):
            if name in ("W1","b1"):
                if name == "W1":
                    for r in range(2):
                        if r != unit and (bi[r] != ai[r]): diff.append(f"W1[{r}]")
                    if bi[unit] != ai[unit]: pass  # the edited row
                else:
                    for e in range(2):
                        if e != unit and bi[e] != ai[e]: diff.append(f"b1[{e}]")
            else:
                if json.dumps([str(v) for v in (bi if isinstance(bi, list) else [bi])], default=str) != \
                   json.dumps([str(v) for v in (ai if isinstance(ai, list) else [ai])], default=str):
                    diff.append(name)
        print(f"  non-edited fields changed: {diff if diff else 'NONE (pure D-move: only W1[unit], b1[unit])'}")

    print("VERDICT:", "PASS" if (found and len(chain)==12 and total_mism==0 and m1==0 and m2==0)
          else "FAIL")

if __name__ == "__main__":
    main()
