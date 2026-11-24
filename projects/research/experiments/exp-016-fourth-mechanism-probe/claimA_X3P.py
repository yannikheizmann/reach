#!/usr/bin/env python3
"""X3P probe — FIRST-HAND machine adjudication of the LAST UNTESTED
branch of the anti-signed genus menu (worklog §6): the B₁₁
CROSSING-OUTSIDE 3-POINT case with MIXED missing slot. Docstring
written BEFORE the run (pre-registration discipline).

THE FLAGGED BRANCH (§6, verbatim): "crossing outside ⟹ 3-point
with mixed missing slot τ-invariant — UNTESTED (flagged)". The §5
stabilizer fact: a 3-point 2-set is τ-invariant under
τ = swap∘(1,1) exactly when the missing slot is mixed. If a
compatible instance passes T1+T2, the menu gains a FIFTH mixed-
block shape (the §6 one-cut/one-forced kill binds only under
σ = id — under σ = PURE SWAP the two mixed blocks may be
τ-conjugates) and B₁₁ gains the 3-point-mixed-missing shape.

HAND CONSTRUCTION (this session, exact): X3P with b1 = (1,1),
rows r1 = ((0, 2/3); −3/2), r2 = ((−1, 1); +1).
  Row 1 at (1,1): m₁ = (2/3)(x₂+1) − 3/2: chord x₂ = 5/4
    (endpoints (−1,5/4),(2,5/4), both edge-interior), cap m₁ > 0
    = TOP band. FORCED < 0 at (1,0) (values −3/2, −13/6);
    STRICT CUT of (0,1) (root x₂ = 5/4 ∈ (−1,2)).
  Row 2 at (1,1): m₂ = −(x₁+1) + (x₂+1) + 1 = −x₁+x₂+1: chord
    x₂ = x₁−1 (endpoints (0,−1),(2,1)), cap m₂ < 0 =
    bottom-right triangle {(0,−1),(2,−1),(2,1)}. FORCED > 0 at
    (0,1) (m₂ = x₂+2 ∈ [1,4]); STRICT CUT of (1,0) (root x₁=0).
  Caps DISJOINT (cap₂ needs x₂ ≤ x₁−1 ≤ 1 < 5/4 ≤ cap₁) ⟹
  chords do NOT cross inside R₁₁ (endpoints on the boundary:
  c2,bottom → c2,right → c1,right → c1,left — non-interleaved).
  c₁c₂ = −3/2 < 0 anti-signed; t₀ = (0,1) mixed.

HAND-DERIVED BLOCK TABLE (all entries strict; no dim-1/dim-0):
  B₀₀ = {(0,1):2}                       (point at t₀)
  B₁₀ = {(0,1):2,(0,0):2}               (row1 forced, row2 cuts)
  B₀₁ = {(0,1):2,(1,1):2}               (row1 cuts, row2 forced)
  B₁₁ = {(0,1):2,(0,0):2,(1,1):2}       (3-point, missing (1,0))
B₁₁ slots: (0,1) ∋ (−1,−1); (0,0) ∋ e.g. (2,−1/2); (1,1) ∋
(−1,3/2); (1,0) = cap₁∩cap₂ = ∅. τ-invariance: (0,1) fixed,
(0,0)↔(1,1) both 2, (1,0)→(1,0) None ✓.

PRE-REGISTERED PREDICTIONS:
  P0 (calibration) CC-X: exactly the frozen 2 ε₂≠0 hits
     {((0,0),(1,1),id,swap), ((0,0),(1,1),swap,swap)}.
  P1 X3P: dims1 ≡ 2 (in-class).
  P2 X3P: paths == the hand table above (the FLAGGED shape).
  P3 X3P: EXACTLY ONE ε₂≠0 T1+T2 hit at FULL level,
     ((0,0),(1,1),swap,swap) — σ = PURE parent swap (fixes
     (0,0),(1,1); conjugates B₁₀↔B₀₁), τ = swap∘(1,1). Hand
     kill of the alternatives: D2 needs a point-valued target
     block (none is); σ=id needs B₁₀ τ-invariant ({(0,1),(0,0)}
     ↦ {(0,1),(1,1)} ✗); the B₀₀ point-match pins τ uniquely.
  P4 X3P fd level: the SAME single hit (the FD set is
     parent-DEPENDENT here — 8 FD joints, image-set checked by
     hand: only σ=swap τ=swap∘(1,1) maps it onto itself).
  P5 X3P exemptions: not form-vanishing, not duplicate
     (r2/r1 ratios: r1 w=(0,2/3) has a zero component with
     r2's −1 ≠ 0 → the duplicate test's bad-flag), not
     strict-forced (both rows strictly cut two parents each).
  P6 X3P transports (both levels, all four outw): at
     outw=(0,0) the flip transports (terminal-constancy, f≡0;
     T1+T2 passers = {identity, flip} — hand-checked: every
     ε₂=0 non-identity tuple FAILS T2); at EVERY LIVE outw the
     flip DIES at T3 (the FD pairs ((1,0),(0,1))↔((0,1),(0,1))
     and ((1,0),(0,0))↔((0,1),(1,1)) and the B₁₁ pairs force
     v₁ = v₂ = 0: e.g. −v₂x₁ = v₁((2/3)x₂−5/6) as forms ⟹
     v = 0) ⟹ transports = {identity} only.
  P7 X3P f non-constant at outw=(1,0) (grid check).
  P8 SAME-SIGN control X3S (r2 = ((−1,1);−1)): ZERO ε₂≠0 hits
     (B₀₀ point at (0,0): the point-match forces ε₂ = 0 for
     both π₂ — §5).
  P9 NESTED-CAPS control X3N (r2 = ((−1/2,−1/2);+1)): B₁₁
     3-point missing ANTI-DIAGONAL (0,0) (cap₁ ⊂ cap₂ nested)
     → NOT τ-invariant → ZERO ε₂≠0 hits (the §6 "missing slot
     anti-diagonal ⟹ dead" branch, machine-confirmed).

VERDICT RULE: P2+P3+P5 PASS ⟹ the flagged branch is REAL ⟹
finding-111 candidate (S5, the cross-conjugate one-cut/one-forced
genus shape) — registration + SECOND HAND AT BIRTH per protocol.
Any FAIL ⟹ the branch dies where the machine says; record
verbatim.

Machinery: structure()/transports() imported VERBATIM from
exp-015 (read-only); net_D/t12 (CORRECT argument order)/
masked_form/strict_forced/duplicate_group/form_vanishing_everywhere
VERBATIM from the E-4 round-2 spotcheck (as in claimA_configT.py).
Exact Fractions; CPU-only; no randomness.
"""

import importlib.util
import itertools
import os
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
EXP7 = os.path.join(ROOT, "experiments", "exp-007-deep-frontier")
EXP15 = os.path.join(ROOT, "experiments", "exp-015-admissible-sign-census")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e7 = _load("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e15 = _load("run_exp015", os.path.join(EXP15, "run_exp015.py"))
rp = e7.e4.rp
structure = e15.structure
transports = e15.transports
all_bits, xorb, perm = e15.all_bits, e15.xorb, e15.perm

BITS2 = all_bits(2)
PERM2 = list(itertools.permutations((0, 1)))
ID, SWAP = (0, 1), (1, 0)
print("BOX =", rp.BOX)


def net_D(b1, rows, outw):
    n2 = len(rows)
    W2 = [[F(c) for c in r] for r, _ in rows]
    b2 = [F(b) for _, b in rows]
    return rp.Net([2, 2, n2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(b1[0]), F(b1[1])]),
        (W2, b2),
        ([[F(c) for c in outw]], [F(0)]),
    ])


def t12(A, B, e1, p1, e2, p2):
    """T1+T2 at FULL level (verbatim from B16, CORRECT order)."""
    n1, n2 = A["n1"], A["n2"]
    if any(A["dims1"][s] != B["dims1"][perm(p1, xorb(e1, s))]
           for s in all_bits(n1)):
        return "T1"
    if not all(A["paths"].get((s, t)) ==
               B["paths"].get((perm(p1, xorb(e1, s)),
                               perm(p2, xorb(e2, t))))
               for s in all_bits(n1) for t in all_bits(n2)):
        return "T2"
    return None


def masked_form(net, j, s):
    b1 = net.layers[0][1]
    W2, b2 = net.layers[1]
    cs = [F(0), F(0)]
    c = F(b2[j])
    for i in (0, 1):
        if s[i] == 1:
            cs[i] += F(W2[j][i])
            c += F(W2[j][i]) * F(b1[i])
    return (cs[0], cs[1], c)


def duplicate_group(net, j):
    W2, b2 = net.layers[1]
    rj, cj = [F(W2[j][0]), F(W2[j][1])], F(b2[j])
    for k in range(len(b2)):
        if k == j:
            continue
        rk, ck = [F(W2[k][0]), F(W2[k][1])], F(b2[k])
        lams = []
        bad = False
        for a, b in ((rk[0], rj[0]), (rk[1], rj[1]), (ck, cj)):
            if b == 0:
                if a != 0:
                    bad = True
                    break
            else:
                lams.append(a / b)
        if bad:
            continue
        lams = set(lams)
        if len(lams) == 1 and next(iter(lams)) != 0:
            return True
    return False


def form_vanishing_everywhere(net, j):
    return all(masked_form(net, j, s) == (F(0), F(0), F(0))
               for s in BITS2)


def strict_forced(net, j):
    b1 = net.layers[0][1]
    for s in BITS2:
        cs1, cs2, c = masked_form(net, j, s)
        if (cs1, cs2, c) == (F(0), F(0), F(0)):
            return False
        lo = [-b1[0] if s[0] == 1 else rp.BOX[0],
              -b1[1] if s[1] == 1 else rp.BOX[0]]
        hi = [rp.BOX[1] if s[0] == 1 else -b1[0],
              rp.BOX[1] if s[1] == 1 else -b1[1]]
        vals = [cs1 * x + cs2 * y + c
                for x in (lo[0], hi[0]) for y in (lo[1], hi[1])]
        if not (all(v > 0 for v in vals) or all(v < 0 for v in vals)):
            return False
    return True


def eval_net(net, x):
    cur = list(x)
    for W, b in net.layers:
        cur = [sum(F(W[i][k]) * cur[k] for k in range(len(cur)))
               + F(b[i]) for i in range(len(W))]
        cur = [max(v, F(0)) for v in cur]
    return cur[0]


def eps2_hits(net):
    st = structure(net)
    hits = []
    for e1 in BITS2:
        for p1 in PERM2:
            for e2 in BITS2:
                for p2 in PERM2:
                    if e2 == (0, 0):
                        continue
                    if t12(st, st, e1, p1, e2, p2) is None:
                        hits.append((e1, e2, p1, p2))
    return st, hits


def print_paths(tag, st):
    print("  %s paths:" % tag)
    for s in BITS2:
        cells = []
        for t in BITS2:
            v = st["paths"].get((s, t))
            cells.append("t=%s:%s" % ("".join(map(str, t)),
                                     v if v is not None else "."))
        print("    s=%s   %s" % ("".join(map(str, s)),
                                 "   ".join(cells)))


results = []


def check(label, cond):
    results.append((label, bool(cond)))
    print("[%s] %s: %s" % ("PASS" if cond else "FAIL", label,
                           "True" if cond else "FALSE"), flush=True)


THIRD = F(1, 3)
X3P_ROWS = [((F(0), F(2, 3)), F(-3, 2)), ((F(-1), F(1)), F(1))]
X3N_ROWS = [((F(0), F(2, 3)), F(-3, 2)),
            ((F(-1, 2), F(-1, 2)), F(1))]
X3S_ROWS = [((F(0), F(2, 3)), F(-3, 2)), ((F(-1), F(1)), F(-1))]
CCX_ROWS = [((F(3, 10), F(1, 5)), F(-1)),
            ((F(-1, 5), F(-3, 10)), F(1))]
B1 = (1, 1)

# ---- P0: CC-X calibration ---------------------------------------------------
ccx = net_D(B1, CCX_ROWS, (1, 0))
stX, hitsX = eps2_hits(ccx)
check("P0 CCX: exactly 2 eps2!=0 hits == frozen pair",
      set(hitsX) == {((0, 0), (1, 1), ID, SWAP),
                     ((0, 0), (1, 1), SWAP, SWAP)} and len(hitsX) == 2)
print("   CCX hits:", hitsX, flush=True)

# ---- P1/P2: X3P class + block table ----------------------------------------
x3p = net_D(B1, X3P_ROWS, (1, 0))
stP, hitsP = eps2_hits(x3p)
check("P1 X3P dims1 all 2", all(stP["dims1"][s] == 2 for s in BITS2))
print_paths("X3P", stP)
HAND_TABLE = {
    ((0, 0), (0, 1)): 2,
    ((1, 0), (0, 1)): 2, ((1, 0), (0, 0)): 2,
    ((0, 1), (0, 1)): 2, ((0, 1), (1, 1)): 2,
    ((1, 1), (0, 1)): 2, ((1, 1), (0, 0)): 2, ((1, 1), (1, 1)): 2,
}
machine_table = {k: v for k, v in stP["paths"].items() if v is not None}
check("P2 X3P paths == hand table (8 FD joints, no others)",
      machine_table == HAND_TABLE)
check("P2b X3P B11 slot (1,0) ABSENT (the 3-point shape)",
      stP["paths"].get(((1, 1), (1, 0))) is None)

# ---- P3/P4: the hit census, both levels --------------------------------------
check("P3 X3P exactly ONE eps2!=0 FULL hit == ((0,0),(1,1),swap,swap)",
      hitsP == [((0, 0), (1, 1), SWAP, SWAP)])
# ---- P4: fd-level hit census (the registered fd-hit-count method:
# zero output layer ⟹ fd-T3 vacuous ⟹ transports_fd at outw=(0,0)
# IS the fd-level T1+T2 pass set) ---------------------------------------------
x3p00 = net_D(B1, X3P_ROWS, (0, 0))
stP00 = structure(x3p00)
trf00 = [tuple(t) for t in transports(stP00, stP00, "full")]
trd00 = [tuple(t) for t in transports(stP00, stP00, "fd")]
print("   X3P outw=(0,0) transports full:", trf00, flush=True)
print("   X3P outw=(0,0) transports fd:  ", trd00, flush=True)
FLIP = ((0, 0), (1, 1), SWAP, SWAP)
IDENT = ((0, 0), (0, 0), ID, ID)
fd_flips = [h for h in trd00 if h[1] != (0, 0)]
check("P4 X3P fd-level eps2!=0 hits == the same single tuple",
      fd_flips == [FLIP])
check("P4b X3P outw=(0,0) full-level passers == {identity, flip}",
      sorted(trf00) == sorted([IDENT, FLIP]))

# ---- P5: exemptions -----------------------------------------------------------
check("P5 X3P row1 not form-vanishing",
      not form_vanishing_everywhere(x3p, 0))
check("P5 X3P row2 not form-vanishing",
      not form_vanishing_everywhere(x3p, 1))
check("P5 X3P row1 not duplicate", not duplicate_group(x3p, 0))
check("P5 X3P row2 not duplicate", not duplicate_group(x3p, 1))
check("P5 X3P row1 not strict-forced", not strict_forced(x3p, 0))
check("P5 X3P row2 not strict-forced", not strict_forced(x3p, 1))

# ---- P6: transports at every live outw ----------------------------------------
for outw in ((1, 0), (0, 1), (1, 1)):
    net = net_D(B1, X3P_ROWS, outw)
    st = structure(net)
    trf = [tuple(t) for t in transports(st, st, "full")]
    trd = [tuple(t) for t in transports(st, st, "fd")]
    print("   X3P outw=%s full: %s" % (outw, trf), flush=True)
    print("   X3P outw=%s fd:   %s" % (outw, trd), flush=True)
    check("P6 X3P outw=%s transports == identity only, both levels"
          % (outw,), trf == [IDENT] and trd == [IDENT])
check("P6b X3P outw=(0,0) flip transports at both levels",
      FLIP in trf00 and FLIP in trd00)

# ---- P7: f non-constant at outw=(1,0) ----------------------------------------
vals = set()
for i in range(-6, 7, 3):
    for j in range(-6, 7, 3):
        vals.add(eval_net(x3p, (F(i, 3), F(j, 3))))
print("   X3P f grid values (outw=(1,0)):", sorted(vals), flush=True)
check("P7 X3P f non-constant at outw=(1,0)", len(vals) > 1)

# ---- P8: same-sign control ----------------------------------------------------
x3s = net_D(B1, X3S_ROWS, (1, 0))
stS, hitsS = eps2_hits(x3s)
check("P8 X3S same-sign: ZERO eps2!=0 hits", len(hitsS) == 0)
print_paths("X3S", stS)

# ---- P9: nested-caps control (missing anti-diagonal) --------------------------
x3n = net_D(B1, X3N_ROWS, (1, 0))
stN, hitsN = eps2_hits(x3n)
print_paths("X3N", stN)
b11_2set = [t for t in BITS2
            if stN["paths"].get(((1, 1), t)) == 2]
print("   X3N B11 2-set:", b11_2set, flush=True)
check("P9 X3N nested-caps: ZERO eps2!=0 hits", len(hitsN) == 0)

# ---- summary -------------------------------------------------------------------
npass = sum(1 for _, ok in results if ok)
print("\nSUMMARY: %d/%d checks PASS" % (npass, len(results)))
for label, ok in results:
    if not ok:
        print("  FAILED:", label)
