#!/usr/bin/env python3
"""λ91 control-anchor probe #2 (DRAFT lane; NON-census: expected-value
probes only). Pre-registered checks:
  (a) F1 (frozen probe's S1 positive control literals): expect 8 eps2!=0
      hits, all tau=swap∘(1,1), 6 with sigma(00)!=00 (frozen probe record);
  (b) a dead-row exemption unit (D2.iii both c=0): rows ((1,-1);0),((1,1);0)
      — expect only EXEMPT-class outcomes (dead rows; record exact hits);
  (c) a single-constant-row unit ((1,0);1),((0,0);5): record exact hits
      for the EXEMPT-DEAD battery unit;
  (d) CB2/CD1 re-derivation with the l79 literals (expect hits, lam=-1).
Exact Fractions; CPU-only; no randomness; no writes outside scratch-l91/.
"""
import importlib.util, itertools, os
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
all_bits, xorb, perm = e15.all_bits, e15.xorb, e15.perm

BITS2 = all_bits(2)
PERM2 = list(itertools.permutations((0, 1)))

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

def enumerate_hits(net):
    A = structure(net)
    assert all(A["dims1"][s] == 2 for s in BITS2), "not in-class"
    hits = []
    for e1 in BITS2:
        for p1 in PERM2:
            for e2 in BITS2:
                if e2 == (0, 0):
                    continue
                for p2 in PERM2:
                    if t12(A, A, e1, p1, e2, p2) is None:
                        hits.append((e1, p1, e2, p2))
    return A, hits

def dup_lam(net):
    (W1, b1), (W2, b2), _ = net.layers
    r1 = list(W2[0]) + [b2[0]]
    r2 = list(W2[1]) + [b2[1]]
    lam = None
    for a, b in zip(r1, r2):
        if a != 0:
            cand = b / a
            if lam is not None and cand != lam:
                return None
            lam = cand
        elif b != 0:
            return None
    return lam

B1 = (F(1), F(1))

print("=== (a) F1: S1 positive control ===")
F1 = net_D(B1, [((-F(1, 8), 0), 1), ((0, -F(1, 8)), -1)], (1, 0))
A, hits = enumerate_hits(F1)
tau_swap11 = [(h[2], h[3]) for h in hits].count(((1, 1), (0, 1)))
nonid = 0
for h in hits:
    sm = {s: tuple(perm(h[1], xorb(h[0], s))) for s in BITS2}
    if sm[(0, 0)] != (0, 0):
        nonid += 1
print("hits: %d (expect 8) | tau=swap∘(1,1): %d (expect 8) | sigma(00)!=00: %d (expect 6)"
      % (len(hits), tau_swap11, nonid))
for s in BITS2:
    tbl = {t: A["paths"].get((s, t)) for t in BITS2}
    print("  B_%s = %s" % (s, {k: v for k, v in tbl.items() if v is not None}))

print("=== (b) dead-row unit (both c=0, D2.iii) ===")
DR = net_D(B1, [((1, -1), 0), ((1, 1), 0)], (1, 0))
A, hits = enumerate_hits(DR)
print("hits: %d | lam: %s" % (len(hits), dup_lam(DR)))
for h in hits[:12]:
    print("   hit", h)
for s in BITS2:
    tbl = {t: A["paths"].get((s, t)) for t in BITS2}
    print("  B_%s = %s" % (s, {k: v for k, v in tbl.items() if v is not None}))

print("=== (c) single-constant-row unit ===")
SC = net_D(B1, [((1, 0), 1), ((0, 0), 5)], (1, 0))
A, hits = enumerate_hits(SC)
print("hits: %d | lam: %s" % (len(hits), dup_lam(SC)))
for h in hits[:12]:
    print("   hit", h)

print("=== (d) CB2 / CD1 (l79 literals) ===")
B2 = net_D(B1, [((-F(1, 3), 0), 1), ((F(1, 3), 0), -1)], (1, 0))
D1i = net_D(B1, [((-1, 0), 1), ((1, 0), -1)], (1, 0))
for nm, net in (("B2", B2), ("D1", D1i)):
    A, hits = enumerate_hits(net)
    nonid = 0
    for h in hits:
        sm = {s: tuple(perm(h[1], xorb(h[0], s))) for s in BITS2}
        if sm[(0, 0)] != (0, 0):
            nonid += 1
    print("%s: hits %d | sigma(00)!=00: %d | lam: %s"
          % (nm, len(hits), nonid, dup_lam(net)))
print("DONE")
