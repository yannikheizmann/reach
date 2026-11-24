#!/usr/bin/env python3
"""Claim-A spot-check (pre-registration BEFORE run; temp scratch).

CONTEXT: portfolio sample "Claim-A (exp-016) formal proof". The hand
analysis (this window) constructed a candidate in the fully-cutting
minimal class ([2,2,2,1], W1=I, both u's cutting) with BOTH rows
strictly forced, opposite signs, at every parent, c_j != 0:

  Variant A:  rows z1 = (1/5)u1 + (1/5)u2 + 1,  z2 = (1/10)u1 + (1/10)u2 - 1
              outw (1,0), beta=(1,1), box [-2,2]^2.
  Variant B:  same but z1 = (0)u1 + (1/5)u2 + 1  (row 1 reads only u2).

Hand-derived block structure: every parent block = single-2-slot at
t=(1,0), all other slots None (both rows strictly one-signed on every
CLOSED parent region; row 1 forced+, row 2 forced-; no touching).

PRE-REGISTERED PREDICTIONS (falsifiable; written before running):
  P1  Variants A,B: dims1[s] == 2 for all four s (in-class).
  P2  Variants A,B: paths keys = exactly the four (s,(1,0)) entries,
      each dim 2; no other feasible joints. terms: 4 FD joints.
  P3  Variant A: T1+T2-passing (full level) tuples with eps2 != 0 are
      EXACTLY the 8 tuples {(e1,p1) any} x {(1,1),swap}; no other.
      (eps2=0 tuples: only (0,0),id pass T2.)
  P4  Variant A transports(): full AND fd level = 1 tuple
      (identity) only — all eps2 != 0 tuples die at T3
      (m1 at (0,0) is the constant 1, at (1,0) affine in x1).
  P5  Variant B transports(): full AND fd level = 2 tuples:
      identity AND ((1,0),(1,1),id,swap). f non-constant
      (= (1/5)max(x2+1,0)+1), i.e. a NON-DEGENERATE self-transport
      with eps2 != 0 in the fully-cutting minimal class.
  P6  Calibration (exp-016 reproduction): D4 self transports =
      {(0,0),(0,0),id,id ; (0,0),(1,0),id,id} at both levels;
      D1 self transports = {identity} and the tuple
      ((0,0),(1,0),swap,id) passes T1+T2 (full) but dies at T3.
  P7  B16-criterion classification of the Variant A/B flip rows
      (eps2=(1,1)): form_vanishing_everywhere = False both rows;
      duplicate_group = False both rows; forced_everywhere = True
      both rows.  Per the B16 REFUTATION criterion (flipped rows
      non-exempt = not form-vanishing, not duplicate): REFUTES.

Machinery: structure()/transports() imported VERBATIM from exp-015
(read-only); t12 stage mirror verbatim from the B16 script.
Exact Fractions; CPU-only; no randomness.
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


FIFTH, TENTH = F(1, 5), F(1, 10)
VA = net_D((1, 1), [((FIFTH, FIFTH), 1), ((TENTH, TENTH), -1)], (1, 0))
VB = net_D((1, 1), [((F(0), FIFTH), 1), ((TENTH, TENTH), -1)], (1, 0))
D1 = net_D((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1))
D4 = net_D((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1))

results = []


def check(label, cond):
    results.append((label, bool(cond)))
    print("[%s] %s: %s" % ("PASS" if cond else "FAIL", label,
                           "True" if cond else "FALSE"))


# ---- P1/P2: structure of Variants A,B --------------------------------
for tag, net in (("A", VA), ("B", VB)):
    st = structure(net)
    check("P1 %s dims1 all 2" % tag,
          all(st["dims1"][s] == 2 for s in BITS2))
    keys = sorted(st["paths"].keys())
    check("P2 %s paths == {(s,(1,0))} x4, all dim 2" % tag,
          len(keys) == 4 and
          all(k[1] == (1, 0) for k in keys) and
          all(st["paths"][k] == 2 for k in keys))
    print("   %s paths keys: %s" % (tag, keys))
    print("   %s fd: %s" % (tag, sorted(st["fd"])))
    print("   %s terms:" % tag)
    for k in sorted(st["fd"]):
        print("     %s -> %s" % (k, st["terms"][k]))

# ---- P3: T1+T2-passing tuples (Variant A) ---------------------------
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
check("P3 A: exactly 8 T1+T2-passing eps2!=0 tuples, all (e2=(1,1),p2=swap)",
      len(hits) == 8 and all(h[1] == (1, 1) and h[3] == (0, 1)
                             for h in hits))
print("   A hits:", hits)

# ---- P4/P5: transports ------------------------------------------------
for tag, net, pred_n in (("A", VA, 1), ("B", VB, 2)):
    st = structure(net)
    for level in ("full", "fd"):
        tr = transports(st, st, level)
        print("   %s transports (%s): n=%d %s"
              % (tag, level, len(tr), tr))
        check("P4/P5 %s transports(%s) count == %d"
              % (tag, level, pred_n), len(tr) == pred_n)
    if tag == "B":
        check("P5 B: flip tuple ((1,0),(1,1),id,swap) in full transports",
              (( (1, 0), (1, 1), (0, 1), (0, 1))) in
              [tuple(t) for t in transports(st, st, "full")])

# ---- P6: calibration D1/D4 ---------------------------------------------
stD1, stD4 = structure(D1), structure(D4)
trD1f = transports(stD1, stD1, "full")
trD4f = transports(stD4, stD4, "full")
print("   D1 self transports (full): %s" % trD1f)
print("   D4 self transports (full): %s" % trD4f)
check("P6 D4 self full count == 2", len(trD4f) == 2)
check("P6 D1 self full count == 1 (identity only)", len(trD1f) == 1)
d1flip = t12(stD1, stD1, (0, 0), (0, 1), (1, 0), (0, 1))
check("P6 D1 tuple ((0,0),(1,0),swap,id) passes T1+T2", d1flip is None)
check("P6 D1 that tuple NOT in transports(full)",
      ((0, 0), (1, 0), (0, 1), (0, 1)) not in
      [tuple(t) for t in trD1f])

# ---- P7: B16-criterion classification of the flipped rows -------------
for tag, net in (("A", VA), ("B", VB)):
    for j in (0, 1):
        fv = form_vanishing_everywhere(net, j)
        du = duplicate_group(net, j)
        print("   %s row %d: form_vanishing=%s duplicate=%s"
              % (tag, j, fv, du))
        check("P7 %s row %d not form-vanishing, not duplicate"
              % (tag, j), (not fv) and (not du))

# strict-sign check (hand claim: both rows strictly one-signed on every
# CLOSED parent region) -- exact rational vertex + edge sampling of the
# masked affine forms on each closed parent box
def strict_forced(net, j):
    b1 = net.layers[0][1]
    for s in BITS2:
        cs1, cs2, c = masked_form(net, j, s)
        if (cs1, cs2, c) == (F(0), F(0), F(0)):
            return False
        # closed parent box in x-coordinates
        lo = [-b1[0] if s[0] == 1 else rp.BOX[0]]
        hi = [rp.BOX[1] if s[0] == 1 else -b1[0]]
        lo.append(-b1[1] if s[1] == 1 else rp.BOX[0])
        hi.append(rp.BOX[1] if s[1] == 1 else -b1[1])
        vals = [cs1 * x + cs2 * y + c
                for x in (lo[0], hi[0]) for y in (lo[1], hi[1])]
        if not (all(v > 0 for v in vals) or all(v < 0 for v in vals)):
            return False
    return True


for tag, net in (("A", VA), ("B", VB)):
    for j in (0, 1):
        check("P7b %s row %d strictly forced (vertex test) all parents"
              % (tag, j), strict_forced(net, j))

# f non-constancy for Variant B (exact evaluation on a fine grid)
def eval_net(net, x):
    vals = []
    cur = list(x)
    for W, b in net.layers:
        cur = [sum(F(W[i][k]) * cur[k] for k in range(len(cur)))
               + F(b[i]) for i in range(len(W))]
        cur = [max(v, F(0)) for v in cur]
        vals.append(cur)
    return vals[-1][0]


xs = [F(-2) + F(i, 8) for i in range(33)]
fvals = {eval_net(VB, (x, y)) for x in xs for y in xs}
check("P5b Variant B f non-constant on the grid", len(fvals) > 1)
fvalsA = {eval_net(VA, (x, y)) for x in xs for y in xs}
check("P4b Variant A f non-constant on the grid", len(fvalsA) > 1)

n_pass = sum(1 for _, ok in results if ok)
print("=== SPOT-CHECK: %d/%d PASS ===" % (n_pass, len(results)))
