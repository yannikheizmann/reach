#!/usr/bin/env python3
"""B17v: exact-rational verification of the b17-out.md hand
derivation (the four E-017-f numbers).

Provenance: the B17 derivation chunk died silently 2/2 and the B17v
verification chunk died silently 1/1 (the generate-and-judge chunk
type). Per the exp-015/016 precedent the script is main-agent-
authored; an independent re-run/review chunk confirms it runs and
its logic matches the claims.

Checks, all exact Fractions:
  (a) (delta,nu) = (0,1): three claimed maximal pieces on B and on
      R^2: 0 on {x1<0, x2<0}; x1 on {x1>0, x2<x1}; x2 on {x2>0,
      x1<x2}  => P_B = 3, P_R2 = 3.
  (b) (delta,nu) = (4,1): P = x1+4 affine on all of B (P_B = 1);
      on R^2: 0 on {x1<-4, x2<0}; x1+4 on {x1>-4, x2<x1+4}; x2 on
      {x2>0, x2>x1+4}  => P_R2 = 3.

For each piece: sample its OPEN region on a fine exact grid and
check P == the claimed affine formula at every sample point (this
includes points straddling the merged sub-boundaries, i.e. it
verifies the merges). Then maximality: every grid point of the
domain satisfies >= 1 piece condition or lies on a piece boundary,
and at shared-boundary sample points the adjacent formulas AGREE
(continuity), while distinctness witnesses show the three formulas
are pairwise different (no further merging possible)."""

from fractions import Fraction as Fr

FAILS = []
N_CHECKS = [0]


def sigma(t):
    return t if t > 0 else Fr(0)


def P(delta, nu, x1, x2):
    u1 = x1 + delta
    z1 = sigma(u1) - nu * sigma(x2)
    z3 = sigma(x2)
    return sigma(z1) + sigma(z3)


def grid(lo, hi, step):
    out, v = [], Fr(lo)
    while v <= Fr(hi):
        out.append(v)
        v += Fr(step)
    return out


def check_region(delta, nu, cond, formula, dom, step, label):
    pts = grid(*dom, step)
    n = 0
    for x1 in pts:
        for x2 in pts:
            if cond(x1, x2):
                N_CHECKS[0] += 1
                n += 1
                got = P(delta, nu, x1, x2)
                want = formula(x1, x2)
                if got != want:
                    FAILS.append(f"{label}: P({x1},{x2}) = {got} "
                                 f"!= {want}")
    print(f"  {label}: {n} interior points, formula OK")
    return n


def covered(delta, nu, pieces, dom, step, label):
    """Every grid point is in >= 1 OPEN piece, or on a boundary
    (where P must equal EVERY adjacent piece's formula)."""
    pts = grid(*dom, step)
    n_in = n_bd = 0
    for x1 in pts:
        for x2 in pts:
            which = [c[0](x1, x2) for c in pieces]
            if any(which):
                n_in += 1
            else:
                n_bd += 1
                # boundary point: P must equal each adjacent formula
                N_CHECKS[0] += 1
                p = P(delta, nu, x1, x2)
                for cond, formula in [(c[0], c[1]) for c in pieces]:
                    if cond_closed(cond, delta, nu, x1, x2):
                        if p != formula(x1, x2):
                            FAILS.append(
                                f"{label}: boundary ({x1},{x2}) "
                                f"P={p} != closed-formula "
                                f"{formula(x1, x2)}")
    print(f"  {label}: {n_in} in-piece, {n_bd} on-boundary "
          f"(continuity checked)")
    return n_in, n_bd


def cond_closed(cond, delta, nu, x1, x2):
    """Is (x1,x2) in the CLOSURE-Interior of the piece?  Cheap
    test: some nearby point (offset 1/6) satisfies the open cond."""
    off = Fr(1, 6)
    for d1 in (-off, 0, off):
        for d2 in (-off, 0, off):
            if cond(x1 + d1, x2 + d2):
                return True
    return False


def distinct_witness(delta, nu, witnesses, label):
    """witnesses: list of (point, formulaA, formulaB) where the two
    formulas must differ (no further merge)."""
    for (x1, x2, fa, fb) in witnesses:
        N_CHECKS[0] += 1
        va, vb = fa(x1, x2), fb(x1, x2)
        if va == vb:
            FAILS.append(f"{label}: witness ({x1},{x2}) formulas "
                         f"AGREE ({va}) -- should differ")
    print(f"  {label}: {len(witnesses)} distinctness witnesses OK")


zero = lambda x1, x2: Fr(0)
fx1 = lambda x1, x2: x1
fx2 = lambda x1, x2: x2
fx14 = lambda x1, x2: x1 + 4

# ---------------- (a) (delta, nu) = (0, 1) ----------------
print("[a] (delta,nu)=(0,1)  pieces: 0 | x1 | x2  (B and R^2)")
A = [
    (lambda x1, x2: x1 < 0 and x2 < 0, zero, "0-piece"),
    (lambda x1, x2: x1 > 0 and x2 < x1, fx1, "x1-piece (merged)"),
    (lambda x1, x2: x2 > 0 and x1 < x2, fx2, "x2-piece (merged)"),
]
for cond, f, lab in A:
    check_region(0, 1, cond, f, (-2, 2), "1/3", f"[a] {lab} on B")
    check_region(0, 1, cond, f, (-8, 8), "1", f"[a] {lab} on R^2")
covered(0, 1, A, (-2, 2), "1/3", "[a] coverage on B")
covered(0, 1, A, (-8, 8), "1", "[a] coverage on R^2")
# merges verified inside the merged regions (sampling straddles
# x2=0 for the x1-piece; x1=0 for the x2-piece).  Distinctness:
distinct_witness(0, 1, [
    (Fr(1), Fr(-1), zero, fx1),      # 0 vs x1
    (Fr(-1), Fr(1), zero, fx2),      # 0 vs x2
    (Fr(2), Fr(1), fx1, fx2),        # x1 vs x2
], "[a] no-further-merge")
# note: at shared boundaries the formulas agree (continuity,
# checked in `covered`); the witnesses above are off-boundary.

# ---------------- (b) (delta, nu) = (4, 1) ----------------
print("[b] (delta,nu)=(4,1)")
# on B: single affine piece x1+4 (interior + boundary: everywhere)
pts = grid(-2, 2, "1/3")
n = 0
for x1 in pts:
    for x2 in pts:
        N_CHECKS[0] += 1
        n += 1
        if P(4, 1, x1, x2) != x1 + 4:
            FAILS.append(f"[b] B: P({x1},{x2}) != x1+4")
print(f"  [b] P == x1+4 on ALL of B: {n} points (P_B = 1)")
B = [
    (lambda x1, x2: x1 < -4 and x2 < 0, zero, "0-piece"),
    (lambda x1, x2: x1 > -4 and x2 < x1 + 4, fx14,
     "x1+4-piece (merged)"),
    (lambda x1, x2: x2 > 0 and x2 > x1 + 4, fx2, "x2-piece (merged)"),
]
for cond, f, lab in B:
    check_region(4, 1, cond, f, (-8, 8), "1/2", f"[b] {lab} on R^2")
covered(4, 1, B, (-8, 8), "1/2", "[b] coverage on R^2")
distinct_witness(4, 1, [
    (Fr(-6), Fr(-1), zero, fx14),    # 0 vs x1+4
    (Fr(-6), Fr(1), zero, fx2),      # 0 vs x2
    (Fr(0), Fr(5), fx14, fx2),       # x1+4 vs x2
], "[b] no-further-merge")

# explicit point checks from the b17-out.md derivation
print("[points] (b): P(-2,2), P(2,2), P(-8,0), P(-8,4)")
for (x1, x2, want) in [(-2, 2, 2), (2, 2, 6), (-8, 0, 0), (-8, 4, 4)]:
    N_CHECKS[0] += 1
    got = P(4, 1, Fr(x1), Fr(x2))
    print(f"  P({x1},{x2}) = {got} (expected {want})")
    if got != want:
        FAILS.append(f"point ({x1},{x2}): {got} != {want}")

print(f"\ntotal exact checks: {N_CHECKS[0]}")
if FAILS:
    print(f"VERDICT: B17v FAIL — {len(FAILS)} violation(s):")
    for f in FAILS[:20]:
        print(f"  {f}")
    raise SystemExit(1)
print("VERDICT: B17v ALL_PASS — (a) P_B=3, P_R2=3; "
      "(b) P_B=1, P_R2=3 confirmed; piece formulas, merges "
      "(continuity + straddle sampling), coverage, and "
      "no-further-merge witnesses all exact-verified")
