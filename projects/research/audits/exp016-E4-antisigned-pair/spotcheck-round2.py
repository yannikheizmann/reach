#!/usr/bin/env python3
"""Claim-A spot-check ROUND 2 (round 1 preserved verbatim:
audits/exp016-E4-antisigned-pair/spotcheck-round1.py / spotcheck-round1-output.txt (registered names) — 17/24, three caught defects).

ROUND-1 SMOKE CATCHES (honest log):
  (1) P3's encoding slip: permutations are tuples, (0,1) = ID and
      (1,0) = SWAP for n=2; the check demanded p2 == (0,1) treating it
      as swap. The DATA was correct: all 8 hits carry e2=(1,1),
      p2=(1,0)=swap exactly as predicted.
  (2) P6's tuple-order slip: t12(A,B,e1,p1,e2,p2) was fed the D1
      killer tuple with p1/p2 in the wrong slots.
  (3) The genuinely WRONG hand prediction (P4/P5): I predicted the
      Variant A flip dies at T3 because the terminal forms differ
      across parents — but the transporting tuple carries sigma =
      ID (eps1=(0,0), pi1=id), and the FD terminal set is the SINGLE
      pattern {(1,0)} at every parent, which the bit-map tau fixes;
      T3 is then TRIVIALLY satisfied. The machinery is right; my
      hand model of which (e1,p1) accompany the flip was wrong.
      Corrected: Variant A transports (both levels) = {identity,
      ((0,0),(1,1),id,swap)}; Variant B = 4 (adds the eps1=(1,0)
      parent-flip ((1,0),(0,0),id,id) and the combined
      ((1,0),(1,1),id,swap)).

ROUND-2 PRE-REGISTERED PREDICTIONS (adjudicating the corrected
statements; the discovery itself is unchanged):
  Q1  Variants A,B: dims1 all 2; paths = exactly the four (s,(1,0))
      entries, all dim 2 (as round 1).
  Q2  Variant A: exactly 8 T1+T2-passing eps2 != 0 tuples, ALL with
      e2=(1,1) and p2=(1,0)=swap (one per (e1,p1) in 8 combos).
  Q3  Variant A: transports full AND fd = 2: {((0,0),(0,0),id,id),
      ((0,0),(1,1),id,swap)}.
  Q4  Variant B: transports full AND fd = 4: identity,
      ((1,0),(0,0),id,id), ((0,0),(1,1),id,swap), ((1,0),(1,1),id,swap).
  Q5  Variant A flip tuple ((0,0),(1,1),id,swap) present at BOTH
      levels; the other 7 T1+T2 hits die at T3 (stage audit).
  Q6  Calibration: D1 self full transports = identity only, and the
      corrected D1 killer tuple (e1=(0,0), p1=(1,0)=swap, e2=(1,0),
      p2=(0,1)=id) passes T1+T2 but not T3; D4 self full = 2.
  Q7  B16-criterion: all four flipped rows (both variants) not
      form-vanishing, not duplicates (REFUTATION criterion met);
      strictly forced at every parent (vertex test); f non-constant.
  Q8  Same-sign control: the same instance with c2=+1 (rows forced
      with the SAME sign) has NO eps2 != 0 T1+T2-passing tuple
      (tau must fix t0=(1,1); swap gives eps2=0; id gives eps2=0).

Machinery: structure()/transports() imported VERBATIM from exp-015
(read-only). Exact Fractions; CPU-only; no randomness.
"""

import importlib.util
import itertools
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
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
ID, SWAP = (0, 1), (1, 0)   # tuple encodings for n=2 permutations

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
    """T1+T2 at FULL level (verbatim from B16)."""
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


FIFTH, TENTH = F(1, 5), F(1, 10)
VA = net_D((1, 1), [((FIFTH, FIFTH), 1), ((TENTH, TENTH), -1)], (1, 0))
VB = net_D((1, 1), [((F(0), FIFTH), 1), ((TENTH, TENTH), -1)], (1, 0))
VS = net_D((1, 1), [((FIFTH, FIFTH), 1), ((TENTH, TENTH), 1)], (1, 0))
D1 = net_D((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1))
D4 = net_D((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1))

results = []


def check(label, cond):
    results.append((label, bool(cond)))
    print("[%s] %s: %s" % ("PASS" if cond else "FAIL", label,
                           "True" if cond else "FALSE"))


# ---- Q1: structure -----------------------------------------------------
for tag, net in (("A", VA), ("B", VB)):
    st = structure(net)
    check("Q1 %s dims1 all 2" % tag,
          all(st["dims1"][s] == 2 for s in BITS2))
    keys = sorted(st["paths"].keys())
    check("Q1 %s paths == {(s,(1,0))} x4, all dim 2" % tag,
          len(keys) == 4 and all(k[1] == (1, 0) for k in keys) and
          all(st["paths"][k] == 2 for k in keys))

# ---- Q2: T1+T2 hits (Variant A) -----------------------------------------
stA = structure(VA)
hits = []
for e1 in BITS2:
    for p1 in PERM2:
        for e2 in BITS2:
            for p2 in PERM2:
                if e2 == (0, 0):
                    continue
                if t12(stA, stA, e1, p1, e2, p2) is None:
                    hits.append((e1, e2, p1, p2))
check("Q2 A: exactly 8 hits, all e2=(1,1), p2=SWAP",
      len(hits) == 8 and all(h[1] == (1, 1) and h[3] == SWAP
                             for h in hits))
print("   A hits:", hits)

# ---- Q3/Q4: transports ---------------------------------------------------
stB, stD1, stD4 = structure(VB), structure(D1), structure(D4)
for tag, st, pred in (("A", stA, 2), ("B", stB, 4)):
    trf = [tuple(t) for t in transports(st, st, "full")]
    trd = [tuple(t) for t in transports(st, st, "fd")]
    print("   %s transports full: %s" % (tag, trf))
    check("Q3/Q4 %s full count == %d" % (tag, pred), len(trf) == pred)
    check("Q3/Q4 %s fd count == %d" % (tag, pred), len(trd) == pred)
    check("Q3/Q4 %s fd == full sets" % tag, trf == trd)
    if tag == "A":
        check("Q5 A flip ((0,0),(1,1),id,swap) in BOTH levels",
              ((0, 0), (1, 1), ID, SWAP) in trf and
              ((0, 0), (1, 1), ID, SWAP) in trd)
    else:
        check("Q4 B expected set",
              set(trf) == {((0, 0), (0, 0), ID, ID),
                           ((1, 0), (0, 0), ID, ID),
                           ((0, 0), (1, 1), ID, SWAP),
                           ((1, 0), (1, 1), ID, SWAP)})

# ---- Q5: stage audit of the 8 A-hits -------------------------------------
trans_set = {tuple(t) for t in transports(stA, stA, "full")}
t3_survivors = [h for h in hits if h in trans_set]
check("Q5 A: exactly 1 of the 8 hits survives T3 (the sigma=id one)",
      len(t3_survivors) == 1 and
      t3_survivors[0] == ((0, 0), (1, 1), ID, SWAP))

# ---- Q6: calibration ------------------------------------------------------
trD1f = [tuple(t) for t in transports(stD1, stD1, "full")]
trD4f = [tuple(t) for t in transports(stD4, stD4, "full")]
check("Q6 D4 self full count == 2 (identity + pure t1-flip)",
      len(trD4f) == 2 and
      ((0, 0), (1, 0), ID, ID) in trD4f)
check("Q6 D1 self full count == 1 (identity only)", len(trD1f) == 1)
killer = t12(stD1, stD1, (0, 0), SWAP, (1, 0), ID)
check("Q6 D1 killer (e1=00, p1=swap, e2=(1,0), p2=id) passes T1+T2",
      killer is None)
check("Q6 D1 killer NOT in transports(full)",
      ((0, 0), (1, 0), SWAP, ID) not in trD1f)

# ---- Q7: B16-criterion + strictness + f -----------------------------------
for tag, net in (("A", VA), ("B", VB)):
    for j in (0, 1):
        check("Q7 %s row %d not form-vanishing, not duplicate"
              % (tag, j),
              (not form_vanishing_everywhere(net, j)) and
              (not duplicate_group(net, j)))
        check("Q7b %s row %d strictly forced (vertex test)"
              % (tag, j), strict_forced(net, j))
xs = [F(-2) + F(i, 8) for i in range(33)]
check("Q7c A f non-constant",
      len({eval_net(VA, (x, y)) for x in xs for y in xs}) > 1)
check("Q7c B f non-constant",
      len({eval_net(VB, (x, y)) for x in xs for y in xs}) > 1)

# ---- Q8: same-sign control -------------------------------------------------
stS = structure(VS)
hitsS = []
for e1 in BITS2:
    for p1 in PERM2:
        for e2 in BITS2:
            for p2 in PERM2:
                if e2 == (0, 0):
                    continue
                if t12(stS, stS, e1, p1, e2, p2) is None:
                    hitsS.append((e1, e2, p1, p2))
check("Q8 same-sign control: 0 T1+T2-passing eps2 != 0",
      len(hitsS) == 0)

n_pass = sum(1 for _, ok in results if ok)
print("=== ROUND-2 SPOT-CHECK: %d/%d PASS ===" % (n_pass, len(results)))
