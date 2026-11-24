#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ62 (UNIT 84) main audit script — items 0–5, exact arithmetic throughout."""
import importlib.util
import itertools
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import l62lib as L  # noqa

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
structure_repo = e15.structure
transports_repo = e15.transports

ID, SWAP = (0, 1), (1, 0)
IDENT = ((0, 0), (0, 0), ID, ID)
FLIP = ((0, 0), (1, 1), SWAP, SWAP)

B11 = (1, 1)
X3P = [((F(0), F(2, 3)), F(-3, 2)), ((F(-1), F(1)), F(1))]
X3S = [((F(0), F(2, 3)), F(-3, 2)), ((F(-1), F(1)), F(-1))]
X3N = [((F(0), F(2, 3)), F(-3, 2)), ((F(-1, 2), F(-1, 2)), F(1))]
CCX = [((F(3, 10), F(1, 5)), F(-1)), ((F(-1, 5), F(-3, 10)), F(1))]
D1R = [((F(1), F(-1)), F(0)), ((F(1), F(1)), F(0))]
D2R = [((F(1), F(-1)), F(2)), ((F(1), F(1)), F(0))]
D4R = [((F(1), F(-1)), F(-3)), ((F(1), F(1)), F(0))]
D5R = [((F(1), F(-1)), F(0)), ((F(0), F(0)), F(1))]
# MY independent S5 instance (own b1 = (1, 1/2), own weights):
M5 = [((F(0), F(1)), F(-2)), ((F(-1), F(2)), F(1))]
M5_B1 = (1, F(1, 2))
# MY both-cutting (configuration-T risk) instance:
T6 = [((F(2), F(1)), F(-2)), ((F(-1), F(-2)), F(2))]

results = []


def check(label, cond):
    results.append((label, bool(cond)))
    print("[%s] %s: %s" % ("PASS" if cond else "FAIL", label,
                           "True" if cond else "False"), flush=True)


def net_D(b1, rows, outw):
    n2 = len(rows)
    W2 = [[F(c) for c in r] for r, _ in rows]
    b2 = [F(b) for _, b in rows]
    return rp.Net([2, 2, n2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(b1[0]), F(b1[1])]),
        (W2, b2),
        ([[F(c) for c in outw]], [F(0)]),
    ])


def show_paths(tag, st):
    print("  %s paths:" % tag)
    for s in L.BITS2:
        cells = ["t=%s:%s" % ("".join(map(str, t)),
                              st["paths"].get((s, t)) if st["paths"].get((s, t)) is not None else ".")
                 for t in L.BITS2]
        print("    s=%s  %s" % ("".join(map(str, s)), "  ".join(cells)))


# =====================================================================
print("=== cross-validation: my independent geometry vs repo machinery ===")
INSTS = {"X3P": (B11, X3P), "X3S": (B11, X3S), "X3N": (B11, X3N),
         "CCX": (B11, CCX), "D1": (B11, D1R), "D2": (B11, D2R),
         "D4": ((3, 1), D4R), "D5": (B11, D5R),
         "M5(l62)": (M5_B1, M5), "T6(l62)": (B11, T6)}
ok_cv = True
for tag, (b1, rows) in INSTS.items():
    mine = L.my_structure(b1, rows, (1, 0))
    rep = structure_repo(net_D(b1, rows, (1, 0)))
    # repo convention: absent slots are MISSING keys (README: "missing keys
    # = None"); mine stores explicit None. Normalize with .get over all 16.
    rep_paths = {k: rep["paths"].get(k) for k in mine["paths"]}
    same = (mine["dims1"] == dict(rep["dims1"])
            and mine["paths"] == rep_paths
            and mine["fd"] == set(rep["fd"]))
    ok_cv &= same
    print("  %-8s dims/paths/fd agree: %s" % (tag, same))
check("CV: my geometry == repo structure() on all 10 instances", ok_cv)

for tag, b1, rows in (("X3P", B11, X3P), ("M5(l62)", M5_B1, M5),
                      ("T6(l62)", B11, T6)):
    ok = True
    for outw in ((0, 0), (1, 0), (0, 1), (1, 1)):
        mine = L.my_structure(b1, rows, outw)
        rep = structure_repo(net_D(b1, rows, outw))
        for lev in ("full", "fd"):
            a = L.my_transports_self(mine, lev)
            b = sorted(tuple(t) for t in transports_repo(rep, rep, lev))
            ok &= (a == b)
            ha = L.eps2_hits(mine, lev)
            hb = [t for t in itertools.product(L.BITS2, L.BITS2, L.PERM2, L.PERM2)
                  if t[1] != (0, 0) and L.my_t12(rep, t[0], t[2], t[1], t[3], lev) is None]
            ok &= (ha == hb)
    print("  %-8s transports+hits agree (4 outw x 2 levels): %s" % (tag, ok))
    check("CV: %s census == repo transports()/t12 everywhere" % tag, ok)

# =====================================================================
print("\n=== ITEM 1: independent S5 instance M5 (b1=(1,1/2), rows (0,1;-2),(-1,2;+1)) ===")
stM = L.my_structure(M5_B1, M5, (1, 0))
check("M5 dims1 == 2 everywhere", all(stM["dims1"][s] == 2 for s in L.BITS2))
HAND_M5 = {(0, 0): {(0, 1)}, (1, 0): {(0, 1), (0, 0)},
           (0, 1): {(0, 1), (1, 1)}, (1, 1): {(0, 1), (0, 0), (1, 1)}}
got = {s: {t for t in L.BITS2 if stM["paths"][(s, t)] == 2} for s in L.BITS2}
check("M5 block table == hand-derived S5 shape (B11 3-point missing (1,0))",
      got == HAND_M5 and stM["paths"][((1, 1), (1, 0))] is None)
hitsM_full = L.eps2_hits(stM, "full")
hitsM_fd = L.eps2_hits(stM, "fd")
check("M5 exactly ONE eps2!=0 T1+T2 hit at FULL == ((0,0),(1,1),swap,swap)",
      hitsM_full == [FLIP])
check("M5 exactly ONE eps2!=0 hit at FD == same tuple", hitsM_fd == [FLIP])
check("M5 anti-signed c1*c2<0 and B00 point t0=(0,1)",
      F(-2) * F(1) < 0 and got[(0, 0)] == {(0, 1)})
nf = [L.form_vanishing_everywhere(M5_B1, M5, j) for j in (0, 1)]
nd = [L.duplicate_group(M5_B1, M5, j) for j in (0, 1)]
nsf = [L.strict_forced(M5_B1, M5, j) for j in (0, 1)]
check("M5 NON-EXEMPT (no fv, no duplicate, no strict-forced)",
      not any(nf) and not any(nd) and not any(nsf))
vals = set()
for i in range(-6, 7, 3):
    for j in range(-6, 7, 3):
        vals.add(L.eval_net(M5_B1, M5, (1, 0), (F(i, 3), F(j, 3))))
check("M5 f non-constant at live outw=(1,0) (grid)", len(vals) > 1)
print("   M5 f grid values:", sorted(vals))

# =====================================================================
print("\n=== ITEM 2: kill re-derivations on X3P (and same-sign X3S) ===")
stP = L.my_structure(B11, X3P, (1, 0))
countsP = {s: sum(1 for t in L.BITS2 if stP["paths"][(s, t)] == 2)
           for s in L.BITS2}
print("   X3P value-2 slot counts per block:", countsP)
ALL = [(e1, e2, p1, p2) for e1 in L.BITS2 for e2 in L.BITS2
       for p1 in L.PERM2 for p2 in L.PERM2 if e2 != (0, 0)]
hitsP = L.eps2_hits(stP, "full")
check("X3P full-level eps2!=0 hits == {((0,0),(1,1),swap,swap)}", hitsP == [FLIP])
kill_count = kill_pin = kill_mixed = 0
for tup in ALL:
    e1, e2, p1, p2 = tup
    if tup == FLIP:
        continue
    assert L.my_t12(stP, e1, p1, e2, p2, "full") is not None
    tgt = L.perm(p1, L.xorb(e1, (0, 0)))          # sigma(0,0)
    if tgt != (0, 0):
        assert countsP[(0, 0)] != countsP[tgt], tup
        kill_count += 1
    elif p1 == SWAP:                              # sigma = swap fixes (0,0)
        assert L.perm(p2, L.xorb(e2, (0, 1))) != (0, 1), tup
        kill_pin += 1
    else:                                         # sigma = id
        s_mixed = None
        for s in ((1, 0), (0, 1)):
            for t in L.BITS2:
                tau_t = L.perm(p2, L.xorb(e2, t))
                if stP["paths"][(s, t)] != stP["paths"][(s, tau_t)]:
                    s_mixed = (s, t, tau_t)
                    break
            if s_mixed:
                break
        assert s_mixed is not None, tup
        kill_mixed += 1
check("X3P kill taxonomy exact: 48 eps2!=0 tuples; the 47 non-flip = "
      "count-kill %d + tau-pin %d + sigma-id-mixed %d"
      % (kill_count, kill_pin, kill_mixed),
      len(ALL) == 48 and kill_count + kill_pin + kill_mixed == 47
      and (kill_count, kill_pin, kill_mixed) == (36, 5, 6))
check("  D2/flip-family kill (sigma in {(1,1,id),(1,1,swap)}: B00(1 slot) vs B11(3 slots) point-valued)",
      countsP[(0, 0)] == 1 and countsP[(1, 1)] == 3
      and all(L.my_t12(stP, (1, 1), p1, e2, p2, "full") is not None
              for (e2, p2) in [(e, q) for e in L.BITS2 if e != (0, 0) for q in L.PERM2]
              for p1 in (ID, SWAP)))
tau_keep_b10 = [((e2, p2)) for e2 in L.BITS2 if e2 != (0, 0) for p2 in L.PERM2
               if {L.perm(p2, L.xorb(e2, t)) for t in L.BITS2
                   if stP["paths"][((1, 0), t)] == 2} ==
               {t for t in L.BITS2 if stP["paths"][((1, 0), t)] == 2}
               and {L.perm(p2, L.xorb(e2, t)) for t in L.BITS2
                    if stP["paths"][((1, 0), t)] is None} ==
               {t for t in L.BITS2 if stP["paths"][((1, 0), t)] is None}]
check("  sigma=id lemma: ONLY tau=((0,1),id) preserves B10; and it breaks B01",
      tau_keep_b10 == [((0, 1), ID)]
      and L.my_t12(stP, (0, 0), ID, (0, 1), ID, "full") is not None)
tau_fix01 = [(e2, p2) for e2 in L.BITS2 if e2 != (0, 0) for p2 in L.PERM2
             if L.perm(p2, L.xorb(e2, (0, 1))) == (0, 1)]
check("  tau pinning: B00 point-match pins tau uniquely to ((1,1),swap)",
      tau_fix01 == [((1, 1), SWAP)])
stS = L.my_structure(B11, X3S, (1, 0))
countsS = {s: sum(1 for t in L.BITS2 if stS["paths"][(s, t)] == 2)
           for s in L.BITS2}
print("   X3S counts:", countsS)
hitsS = L.eps2_hits(stS, "full")
check("X3S same-sign control: ZERO eps2!=0 hits (both levels)",
      hitsS == [] and L.eps2_hits(stS, "fd") == [])
ok_ss = True
# X3S: the single-slot blocks B00 and B10 both sit at the DIAGONAL slot
# (0,0) (same-sign forced corner); multi-slot blocks B01(3), B11(4).
for tup in ALL:
    e1, e2, p1, p2 = tup
    tgt = L.perm(p1, L.xorb(e1, (0, 0)))
    if countsS[tgt] == 1:
        # point-to-point: B00's present slot (0,0) must map to the target's
        # present slot, which is ALSO the diagonal (0,0) -> pi2(eps2)=(0,0)
        ok_ss &= (L.perm(p2, e2) != (0, 0))
        ok_ss &= (stS["paths"][((0, 0), (0, 0))] == 2
                  and stS["paths"][((tgt, (0, 0)))] == 2
                  and stS["paths"][((0, 0), L.perm(p2, e2))] is None)
    else:
        ok_ss &= (countsS[(0, 0)] != countsS[tgt])
check("  same-sign kill re-derivation: point blocks at DIAGONAL slot (0,0) "
      "force pi2(eps2)=(0,0) i.e. eps2=0; else count-kill (1 vs 3/4)",
      ok_ss and countsS == {(0, 0): 1, (0, 1): 3, (1, 0): 1, (1, 1): 4}
      and stS["paths"][((1, 0), (0, 0))] == 2
      and stS["paths"][((1, 0), (0, 1))] is None)
stN = L.my_structure(B11, X3N, (1, 0))
b11n = [t for t in L.BITS2 if stN["paths"][((1, 1), t)] == 2]
check("X3N nested-caps control: B11 2-set == anti-diagonal-missing [(0,0),(0,1),(1,0)], ZERO hits",
      sorted(b11n) == [(0, 0), (0, 1), (1, 0)]
      and L.eps2_hits(stN, "full") == [] and L.eps2_hits(stN, "fd") == [])

# =====================================================================
print("\n=== ITEM 3: T3 mechanism at live outw (X3P and M5) ===")
for tag, b1, rows in (("X3P", B11, X3P), ("M5(l62)", M5_B1, M5)):
    pairs, eqs, basis = L.t3_nullspace(b1, rows, FLIP)
    print("   %s T3 constraint pairs:" % tag)
    for (k, kimg) in pairs:
        print("      %s -> %s" % (k, kimg))
    print("   %s T3 equations (rows (c1,c2): c1*v1+c2*v2=0):" % tag, eqs)
    check("%s T3 nullspace == {0} (flip transports ONLY at outw=(0,0))"
          % tag, basis == [])
    stz = L.my_structure(b1, rows, (0, 0))
    check("%s outw=(0,0): T1+T2 passers == {identity, flip} at BOTH levels"
          % tag,
          L.t12_passers(stz, "full") == sorted([IDENT, FLIP])
          and L.t12_passers(stz, "fd") == sorted([IDENT, FLIP]))
    ok = True
    for outw in ((0, 0), (1, 0), (0, 1), (1, 1)):
        st = L.my_structure(b1, rows, outw)
        trf = L.my_transports_self(st, "full")
        trd = L.my_transports_self(st, "fd")
        want = sorted([IDENT, FLIP]) if outw == (0, 0) else [IDENT]
        ok &= (trf == want and trd == want)
        print("   %s outw=%s full=%s fd=%s" % (tag, outw, trf, trd))
    check("%s transports: {id,flip} at (0,0) both levels; identity-only at ALL live outw" % tag, ok)

# =====================================================================
print("\n=== ITEM 4: BOTH-CUTTING mixed-block risk (my instance T6) ===")
stT = L.my_structure(B11, T6, (1, 0))
show_paths("T6", stT)
check("T6 dims1 == 2 everywhere (in-class, both u's cutting)",
      all(stT["dims1"][s] == 2 for s in L.BITS2))
gotT = {s: {t for t in L.BITS2 if stT["paths"][(s, t)] == 2} for s in L.BITS2}
print("   T6 blocks:", gotT)
check("T6 BOTH rows strictly cut BOTH mixed parents; B10 misses (0,0), B01 misses (1,1)",
      gotT[(1, 0)] == {(0, 1), (1, 0), (1, 1)}
      and gotT[(0, 1)] == {(0, 1), (1, 0), (0, 0)}
      and all(stT["paths"][((1, 0), t)] == 2 for t in ((1, 1), (1, 0), (0, 1)))
      and all(stT["paths"][((0, 1), t)] == 2 for t in ((0, 0), (1, 0), (0, 1))))
check("T6 B11 == ALL-4 (interior chord crossing), B00 point t0=(0,1)",
      gotT[(1, 1)] == {(0, 0), (0, 1), (1, 0), (1, 1)} and gotT[(0, 0)] == {(0, 1)})
hitsT_full = L.eps2_hits(stT, "full")
hitsT_fd = L.eps2_hits(stT, "fd")
print("   T6 full hits:", hitsT_full)
print("   T6 fd hits:  ", hitsT_fd)
check("T6: the BOTH-CUTTING configuration T1+T2-PASSES — risk REAL: exactly "
      "((0,0),(1,1),swap,swap) at BOTH levels",
      hitsT_full == [FLIP] and hitsT_fd == [FLIP])
nf = [L.form_vanishing_everywhere(B11, T6, j) for j in (0, 1)]
nd = [L.duplicate_group(B11, T6, j) for j in (0, 1)]
nsf = [L.strict_forced(B11, T6, j) for j in (0, 1)]
check("T6 NON-EXEMPT per B16 functions (not fv/dup/strict-forced), anti-signed",
      not any(nf) and not any(nd) and not any(nsf) and F(-2) * F(2) < 0)
pairs, eqs, basis = L.t3_nullspace(B11, T6, FLIP)
print("   T6 T3 pairs:", pairs)
print("   T6 T3 equations:", eqs)
check("T6 T3 nullspace == {0} (transports ONLY at terminal-constancy)",
      basis == [])
ok = True
for outw in ((0, 0), (1, 0), (0, 1), (1, 1)):
    st = L.my_structure(B11, T6, outw)
    trf = L.my_transports_self(st, "full")
    trd = L.my_transports_self(st, "fd")
    want = sorted([IDENT, FLIP]) if outw == (0, 0) else [IDENT]
    ok &= (trf == want and trd == want)
    print("   T6 outw=%s full=%s fd=%s" % (outw, trf, trd))
check("T6 transports: {id,flip} at (0,0); identity-only at all live outw", ok)
vals = set()
for i in range(-6, 7, 3):
    for j in range(-6, 7, 3):
        vals.add(L.eval_net(B11, T6, (1, 0), (F(i, 3), F(j, 3))))
check("T6 f non-constant at live outw=(1,0)", len(vals) > 1)
print("   T6 f grid values:", sorted(vals))

# =====================================================================
print("\n=== ITEM 5: claim-text defect search ===")
mf = L.masked_form(B11, X3P, 0, (1, 0))
check("recorded docstring defect CONFIRMED: row-1 masked form at (1,0) is the "
      "CONSTANT -3/2 (values -3/2,-13/6 are the UNMASKED z1 range)",
      mf == (F(0), F(0), F(-3, 2)))
z1_unmasked = lambda x: F(2, 3) * (x[1] + 1) - F(3, 2)
check("  -13/6 == unmasked z1 at x2=-2 (inactive-coordinate term), i.e. the "
      "docstring quote is the unmasked form",
      z1_unmasked((F(0), F(-2))) == F(-13, 6))
# docstring P6 example equation check
stP00 = L.my_structure(B11, X3P, (0, 0))
pairsP, eqsP, _ = L.t3_nullspace(B11, X3P, FLIP)
img_of_pair = dict(pairsP)
check("P6 docstring 'e.g.' equation is NOT an actual T3 constraint: image of "
      "((1,0),(0,1)) is ((0,1),(0,1)) (v2*(-x1) vs v2*(x2+2)); the quoted RHS "
      "v1*((2/3)x2-5/6) would need joint ((0,1),(1,0)) which is ABSENT",
      img_of_pair[((1, 0), (0, 1))] == ((0, 1), (0, 1))
      and stP00["paths"][((0, 1), (1, 0))] is None)
m1_11 = L.masked_form(B11, X3P, 0, (1, 1))
m2_11 = L.masked_form(B11, X3P, 1, (1, 1))
check("  the B11 pair constraint 0 = v1*((2/3)x2-5/6)+v2*(-x1+x2+1) IS real "
      "(pair ((1,1),(0,0))->((1,1),(1,1)))",
      img_of_pair[((1, 1), (0, 0))] == ((1, 1), (1, 1))
      and m1_11 == (F(0), F(2, 3), F(-5, 6))
      and m2_11 == (F(-1), F(1), F(1)))


def slot_of(x, s):
    r = []
    for j in (0, 1):
        a1, a2, c = L.masked_form(B11, X3P, j, s)
        v = a1 * x[0] + a2 * x[1] + c
        r.append(1 if v >= 0 else 0)
    return tuple(r)


check("E-8 B11 slot witnesses: (-1,-1)->(0,1); (2,-1/2)->(0,0); (-1,3/2)->(1,1); cap1^cap2 empty",
      slot_of((F(-1), F(-1)), (1, 1)) == (0, 1)
      and slot_of((F(2), F(-1, 2)), (1, 1)) == (0, 0)
      and slot_of((F(-1), F(3, 2)), (1, 1)) == (1, 1)
      and stP["paths"][((1, 1), (1, 0))] is None)
m1_01 = L.masked_form(B11, X3P, 0, (0, 1))
m2_10 = L.masked_form(B11, X3P, 1, (1, 0))
check("E-8 geometry claims: row1 chord x2=5/4 at (1,1) and (0,1)-cut; row2 "
      "chord -x1+x2+1=0, (1,0)-cut root x1=0, (0,1)-forced x2+2 in [1,4]",
      m1_01 == (F(0), F(2, 3), F(-5, 6)) and m2_10 == (F(-1), F(0), F(0))
      and m1_11 == (F(0), F(2, 3), F(-5, 6))
      and L.masked_form(B11, X3P, 1, (0, 1)) == (F(0), F(1), F(2)))

print("\nSUMMARY: %d/%d checks PASS" % (sum(1 for _, o in results if o), len(results)))
for lab, ok in results:
    if not ok:
        print("  FAILED:", lab)
