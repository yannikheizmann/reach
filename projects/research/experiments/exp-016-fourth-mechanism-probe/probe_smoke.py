#!/usr/bin/env python3
"""Exp-016 smoke probe, ROUND 2 (pre-run; registered in README S7).

Round 1 (probe-output-run1.txt) falsified the original hand model;
this round checks the CORRECTED registered tables (README S4) for all
six nets:
  (a) block tables vs machinery structure() (every parent, slot);
  (b) FD sets;
  (c) term-key relations: within-parent uniformity for all nets;
      across-parent key counts (D1/D1p/D2/D3: 4 distinct; D4: 2;
      D5: 1 constant);
  (d) row-form attributions (bloom/cut/fpos/fnegseg) by exact
      rational sampling of strict parent interiors + boundary
      witnesses;
  (e) function claims: f(D1)=f(D2)=f(D3)=max(x1+1,0)+max(x2+1,0),
      f(D1p)=max(x1,0)+max(x2,0), f(D4)=(x1+3)+max(x2+1,0),
      f(D5)=1 (constant);
  (f) dims1 patterns: all-2 (D1,D1p,D2,D3,D5); D4: feasible
      (1,1),(1,0) = 2, (0,0),(0,1) = None.

Exact Fractions; no randomness; CPU-only.
"""

import importlib.util
import itertools
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))
EXP15 = os.path.normpath(
    os.path.join(HERE, "..", "exp-015-admissible-sign-census"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e7 = _load("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e15 = _load("run_exp015", os.path.join(EXP15, "run_exp015.py"))
rp = e7.e4.rp
structure = e15.structure

BITS = lambda n: list(itertools.product((0, 1), repeat=n))


# ---------------------------------------------------------------- nets --

def net_D(b1, rows, outw):
    n2 = len(rows)
    W2 = [[F(c) for c in r] for r, _ in rows]
    b2 = [F(b) for _, b in rows]
    return rp.Net([2, 2, n2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(b1[0]), F(b1[1])]),
        (W2, b2),
        ([[F(c) for c in outw]], [F(0)]),
    ])


NETS = {
    "D1":  net_D((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
    "D1p": net_D((0, 0), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
    "D2":  net_D((1, 1), [((1, -1), 2), ((1, 1), 0)], (0, 1)),
    "D3":  net_D((1, 1), [((1, -1), 0), ((2, -1), 0), ((1, 1), 0)],
                 (0, 0, 1)),
    "D4":  net_D((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1)),
    "D5":  net_D((1, 1), [((1, -1), 0), ((0, 0), 1)], (0, 1)),
}
STS = {name: structure(net) for name, net in NETS.items()}
N2 = {name: NETS[name].sizes[2] for name in NETS}

# ------------------------------------------------- registered tables ---

def blk2(a, b, c, d):          # rows t1=0,1; cols t2=0,1
    return {(0, 0): a, (0, 1): b, (1, 0): c, (1, 1): d}


SYM02, B22 = blk2(0, 2, 0, 2), blk2(2, 2, 2, 2)
B_1_2_1_1 = blk2(1, 2, 1, 1)     # D1 (0,1)
B_1_1_1_2 = blk2(1, 1, 1, 2)     # D1 (1,0)
D2_00 = blk2(None, None, 2, 2)
D2_11 = blk2(None, 2, 0, 2)
D2_10 = blk2(None, None, 1, 2)
D2_01 = blk2(None, 2, 1, 2)
D5_10 = blk2(None, 1, None, 2)
D5_01 = blk2(None, 2, None, 1)

D3B000 = {(t1, t2, t3): 2 for t1 in (0, 1) for t2 in (0, 1)
          for t3 in (0, 1)}
D3B110 = {(0, 0, 1): 2, (0, 1, 1): 2, (1, 0, 1): 0, (1, 1, 1): 2,
          (0, 0, 0): 0, (0, 1, 0): 0, (1, 0, 0): 0, (1, 1, 0): 0}
D3B100 = {(t1, t2, t3): (2 if (t1, t2, t3) == (1, 1, 1) else 1)
          for t1 in (0, 1) for t2 in (0, 1) for t3 in (0, 1)}
D3B010 = {(t1, t2, t3): (2 if (t1, t2, t3) == (0, 0, 1) else 1)
          for t1 in (0, 1) for t2 in (0, 1) for t3 in (0, 1)}

HAND_BLOCKS = {
    "D1":  {(0, 0): B22, (1, 1): SYM02, (1, 0): B_1_1_1_2,
            (0, 1): B_1_2_1_1},
    "D1p": {(0, 0): B22, (1, 1): SYM02, (1, 0): B_1_1_1_2,
            (0, 1): B_1_2_1_1},
    "D2":  {(0, 0): D2_00, (1, 1): D2_11, (1, 0): D2_10,
            (0, 1): D2_01},
    "D3":  {(0, 0): D3B000, (1, 1): D3B110, (1, 0): D3B100,
            (0, 1): D3B010},
    "D4":  {(1, 1): blk2(None, 2, None, 2), (1, 0): blk2(None, 2, None, 2)},
    "D5":  {(0, 0): blk2(None, 2, None, 2), (1, 1): blk2(None, 2, None, 2),
            (1, 0): D5_10, (0, 1): D5_01},
}

HAND_FD = {
    "D1":  ({((0, 0), t) for t in BITS(2)}
            | {((1, 1), (0, 1)), ((1, 1), (1, 1)),
               ((1, 0), (1, 1)), ((0, 1), (0, 1))}),
    "D1p": ({((0, 0), t) for t in BITS(2)}
            | {((1, 1), (0, 1)), ((1, 1), (1, 1)),
               ((1, 0), (1, 1)), ((0, 1), (0, 1))}),
    "D2":  {((0, 0), (1, 0)), ((0, 0), (1, 1)), ((1, 1), (0, 1)),
            ((1, 1), (1, 1)), ((1, 0), (1, 1)), ((0, 1), (0, 1)),
            ((0, 1), (1, 1))},
    "D3":  ({((0, 0), t) for t in BITS(3)}
            | {((1, 1), (0, 0, 1)), ((1, 1), (0, 1, 1)),
               ((1, 1), (1, 1, 1)), ((1, 0), (1, 1, 1)),
               ((0, 1), (0, 0, 1))}),
    "D4":  {((1, 0), (0, 1)), ((1, 0), (1, 1)),
            ((1, 1), (0, 1)), ((1, 1), (1, 1))},
    "D5":  ({((0, 0), (0, 1)), ((0, 0), (1, 1)),
             ((1, 1), (0, 1)), ((1, 1), (1, 1))}
            | {((1, 0), (1, 1)), ((0, 1), (0, 1))}),
}

# expected number of DISTINCT FD term keys per net
TERM_KEY_COUNT = {"D1": 4, "D1p": 4, "D2": 4, "D3": 4, "D4": 2, "D5": 1}

# row-form attribution claims: (parent, row) -> claim
#   bloom: z == 0 on all strict-inside samples
#   cut:   both strict signs present among strict-inside samples
#   fpos:  z > 0 on all strict-inside samples
#   fnegseg: z < 0 on all strict-inside samples AND z == 0 on the
#            touching segment {(x1,-1): x1 <= -1} (boundary witnesses)
CUT, BLOOM, FPOS, FNEGSEG = "cut", "bloom", "fpos", "fnegseg"
CLAIMS = {
    "D1":  {((0, 0), 0): BLOOM, ((0, 0), 1): BLOOM,
            ((1, 1), 0): CUT, ((1, 1), 1): FPOS,
            ((1, 0), 0): FPOS, ((1, 0), 1): FPOS,
            ((0, 1), 0): FNEGSEG, ((0, 1), 1): FPOS},
    "D1p": {((0, 0), 0): BLOOM, ((0, 0), 1): BLOOM,
            ((1, 1), 0): CUT, ((1, 1), 1): FPOS,
            ((1, 0), 0): FPOS, ((1, 0), 1): FPOS,
            ((0, 1), 0): FNEGSEG, ((0, 1), 1): FPOS},
    "D2":  {((0, 0), 0): FPOS, ((0, 0), 1): BLOOM,
            ((1, 1), 0): CUT, ((1, 1), 1): FPOS,
            ((1, 0), 0): FPOS, ((1, 0), 1): FPOS,
            ((0, 1), 0): CUT, ((0, 1), 1): FPOS},
    "D3":  {((0, 0), 0): BLOOM, ((0, 0), 1): BLOOM, ((0, 0), 2): BLOOM,
            ((1, 1), 0): CUT, ((1, 1), 1): CUT, ((1, 1), 2): FPOS,
            ((1, 0), 0): FPOS, ((1, 0), 1): FPOS, ((1, 0), 2): FPOS,
            ((0, 1), 0): FNEGSEG, ((0, 1), 1): FNEGSEG,
            ((0, 1), 2): FPOS},
    "D4":  {((1, 1), 0): CUT, ((1, 1), 1): FPOS,
            ((1, 0), 0): CUT, ((1, 0), 1): FPOS},
    "D5":  {((0, 0), 0): BLOOM, ((0, 0), 1): FPOS,
            ((1, 1), 0): CUT, ((1, 1), 1): FPOS,
            ((1, 0), 0): FPOS, ((1, 0), 1): FPOS,
            ((0, 1), 0): FNEGSEG, ((0, 1), 1): FPOS},
}

# corner-touch witnesses: (net, row, point) -> expected z == 0
CORNER_CHECKS = [
    ("D1", 1, (F(-1), F(-1))), ("D1p", 1, (F(0), F(0))),
    ("D2", 1, (F(-1), F(-1))), ("D3", 2, (F(-1), F(-1))),
    ("D5", 0, (F(-1), F(-1))),
]

HAND_DIMS1 = {"D1": 2, "D1p": 2, "D2": 2, "D3": 2, "D4": "special",
              "D5": 2}

# ------------------------------------------------------ exact helpers ---

def relu(x):
    return x if x > 0 else F(0)


def eval_net(net, x):
    v = [F(x[0]), F(x[1])]
    for W, b in net.layers[:-1]:
        v = [relu(sum((F(W[j][k]) * v[k] for k in range(len(v))), F(0))
                  + F(b[j])) for j in range(len(b))]
    W, b = net.layers[-1]
    return sum((F(W[0][k]) * v[k] for k in range(len(v))), F(0)) + F(b[0])


FINE = [F(-2) + F(i, 8) for i in range(33)]     # step 1/8 over [-2,2]
GRID = [F(-2) + F(i, 4) for i in range(17)]    # step 1/4 over [-2,2]


def parent_strict_samples(net, s):
    """Rational points strictly inside parent s (closed boundaries
    excluded). Empty list for infeasible parents."""
    b1 = net.layers[0][1]
    out = []
    for x1 in FINE:
        for x2 in FINE:
            u1, u2 = x1 + b1[0], x2 + b1[1]
            if ((u1 > 0) if s[0] == 1 else (u1 < 0)) and \
               ((u2 > 0) if s[1] == 1 else (u2 < 0)):
                out.append((x1, x2))
    return out


def rowval(net, j, x):
    b1 = net.layers[0][1]
    W2, b2 = net.layers[1]
    a = [relu(x[0] + b1[0]), relu(x[1] + b1[1])]   # W1 = I by design
    return sum((F(W2[j][k]) * a[k] for k in range(2)), F(0)) + F(b2[j])


# ------------------------------------------------------------- checks ---

def main():
    fails = []
    print("=== exp-016 smoke probe (round 2) ===")

    # (f) dims1
    for name in NETS:
        if name == "D4":
            exp = {(0, 0): None, (0, 1): None, (1, 0): 2, (1, 1): 2}
            ok = all(STS["D4"]["dims1"][s] == exp[s] for s in BITS(2))
            print("[D4] dims1 == {feasible(1,.)=2, (0,.)=None}: %s"
                  % ("PASS" if ok else "FAIL %s"
                     % {s: STS["D4"]["dims1"][s] for s in BITS(2)}))
            if not ok:
                fails.append(("D4", "dims1"))
            continue
        bad = [s for s in BITS(2) if STS[name]["dims1"][s] != 2]
        print("[%s] dims1 == 2 everywhere: %s"
              % (name, "PASS" if not bad else "FAIL %s" % bad))
        if bad:
            fails.append((name, "dims1", bad))

    # (a) block tables
    for name in NETS:
        diffs = []
        for s in BITS(2):
            for t in BITS(N2[name]):
                mach = STS[name]["paths"].get((s, t))
                hand = HAND_BLOCKS[name].get(s, {}).get(t)
                if mach != hand:
                    diffs.append((s, t, hand, mach))
        print("[%s] block tables: %s (%d slots)"
              % (name, "PASS" if not diffs else "FAIL %s" % diffs,
                 4 * (2 ** N2[name])))
        if diffs:
            fails.append((name, "blocks", diffs))

    # (b) FD sets
    for name in NETS:
        mach = set(STS[name]["fd"])
        hand = HAND_FD[name]
        ok = mach == hand
        print("[%s] FD set: %s (|mach|=%d, |hand|=%d)"
              % (name, "PASS" if ok else
                 "FAIL mach-only=%s hand-only=%s"
                 % (sorted(mach - hand), sorted(hand - mach)),
                 len(mach), len(hand)))
        if not ok:
            fails.append((name, "fd", (sorted(mach - hand),
                                       sorted(hand - mach))))

    # (c) term-key relations
    for name in NETS:
        by_parent = {}
        for (s, t) in STS[name]["fd"]:
            by_parent.setdefault(s, set()).add(STS[name]["terms"][(s, t)])
        within_ok = all(len(v) == 1 for v in by_parent.values())
        nkeys = len(set(next(iter(v)) for v in by_parent.values()))
        keys_ok = nkeys == TERM_KEY_COUNT[name]
        print("[%s] terms: within-parent uniform %s, distinct keys "
              "%d/%d %s"
              % (name, "PASS" if within_ok else "FAIL", nkeys,
                 TERM_KEY_COUNT[name], "PASS" if keys_ok else "FAIL"))
        if not within_ok or not keys_ok:
            fails.append((name, "terms", (within_ok, nkeys)))

    # (d) row-form attributions
    for name in NETS:
        n_bad = 0
        for (s, j), claim in sorted(CLAIMS[name].items()):
            pts = parent_strict_samples(NETS[name], s)
            vals = [rowval(NETS[name], j, x) for x in pts]
            if claim == "bloom":
                ok = all(v == 0 for v in vals)
            elif claim == "cut":
                ok = any(v < 0 for v in vals) and any(v > 0 for v in vals)
            elif claim == "fpos":
                ok = all(v > 0 for v in vals)
            elif claim == "fnegseg":
                seg = [rowval(NETS[name], j, (F(-3, 2), F(-1))),
                       rowval(NETS[name], j, (F(-2), F(-1)))]
                ok = (all(v < 0 for v in vals)
                      and all(v == 0 for v in seg))
            if not ok:
                n_bad += 1
                fails.append((name, "claim", ((s, j), claim)))
                print("[%s] row-form claim FAIL: parent %s row %d "
                      "claim %s" % (name, s, j, claim))
        print("[%s] row-form attributions: %s (%d claims)"
              % (name, "PASS" if n_bad == 0 else "FAIL",
                 len(CLAIMS[name])))

    # corner-touch witnesses
    for (name, j, pt) in CORNER_CHECKS:
        z = rowval(NETS[name], j, pt)
        ok = z == 0
        print("[%s] corner witness row %d at %s (z=%s): %s"
              % (name, j, tuple(pt), z, "PASS" if ok else "FAIL"))
        if not ok:
            fails.append((name, "corner", (j, z)))

    # slot witness: D1 (1,1) t=(0,0)/(1,0) slots are EXACTLY the
    # corner (dim 0): no strict-inside point has z2 <= 0 there
    pts = parent_strict_samples(NETS["D1"], (1, 1))
    bad = [x for x in pts if rowval(NETS["D1"], 1, x) <= 0]
    corner_ok = (rowval(NETS["D1"], 1, (F(-1), F(-1))) == 0
                 and rowval(NETS["D1"], 0, (F(-1), F(-1))) == 0)
    ok = (not bad) and corner_ok
    print("[D1] (1,1) corner-slot witness: %s (strict-inside hits=%d, "
          "corner weak-feasible=%s)"
          % ("PASS" if ok else "FAIL", len(bad), corner_ok))
    if not ok:
        fails.append(("D1", "slotwitness", (len(bad), corner_ok)))

    # (e) function claims
    def fshift(x, b):
        return relu(x[0] + b) + relu(x[1] + b)

    def fD4(x):
        return (x[0] + F(3)) + relu(x[1] + 1)

    claims = [("D1", lambda x: fshift(x, 1)), ("D2", lambda x: fshift(x, 1)),
              ("D3", lambda x: fshift(x, 1)), ("D1p", lambda x: fshift(x, 0)),
              ("D4", fD4), ("D5", lambda x: F(1))]
    for name, ftarget in claims:
        bad = []
        for x1 in GRID:
            for x2 in GRID:
                x = (x1, x2)
                if eval_net(NETS[name], x) != ftarget(x):
                    bad.append(x)
        print("[%s] function claim: %s (%d points)"
              % (name, "PASS" if not bad else "FAIL e.g. %s" % bad[:3],
                 len(GRID) ** 2))
        if bad:
            fails.append((name, "function", bad[:3]))

    print("=== VERDICT: %s ==="
          % ("ALL_PASS" if not fails else "FAILURES: %s" % (fails,)))
    return fails


if __name__ == "__main__":
    main()
