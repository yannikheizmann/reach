#!/usr/bin/env python3
"""λ79 second-hand verification probe (UNIT 98, Claim-A design draft).
Pre-registered checks:
  (a) re-run FA/probe_d2i_closure.py, diff vs frozen probe_d2i_output.txt;
  (b) enumerate the affine sigma maps with sigma(00)!=00 (draft addendum
      claims FIVE with (11,id)==(11,swap) — we expect SIX distinct);
  (c) fixed-point census of all six eps2!=0 tau maps (order-4 swaps fix
      nothing — closes the worklog §5 completeness gap);
  (d) W1: hand-built D2.ii instance (b1=(1,1); r1=((-1,-1);7);
      r2=((1,-1);0)) — expect the T1+T2 hit ((1,1),id,(0,1),id) with
      eps2!=0, sigma(00)=(1,1), |T0|=2, non-exempt;
  (e) sigma=id both-cutting: lambda62 T6 rows ((2,1);-2),((-1,-2);2) and a
      fresh instance — expect ZERO eps2!=0 sigma=id T1+T2 hits;
  (f) duplicate flags: B2/D1 lam=-1; W1 no lam.
Exact Fractions; CPU-only; no randomness. Machinery VERBATIM from exp-015
/ exp-007 (same loading as the frozen probe).
"""
import importlib.util, itertools, os, subprocess, sys
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
EXP7 = os.path.join(ROOT, "experiments", "exp-007-deep-frontier")
EXP15 = os.path.join(ROOT, "experiments", "exp-015-admissible-sign-census")
FA = os.path.join(ROOT, "knowledge", "frontiers", "FA")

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

def sig_map(e1, p1):
    return {s: tuple(perm(p1, xorb(e1, s))) for s in BITS2}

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

print("=== (a) frozen probe re-run diff ===")
out = subprocess.run([sys.executable, os.path.join(FA, "probe_d2i_closure.py")],
                     capture_output=True, text=True)
frozen = open(os.path.join(FA, "probe_d2i_output.txt")).read()
print("byte-identical to frozen probe_d2i_output.txt:", out.stdout == frozen)
if out.stdout != frozen:
    print("STDOUT (first 2000 chars):\n", out.stdout[:2000])
    print("STDERR:", out.stderr[:2000])

print("\n=== (b) affine sigma maps with sigma(00)!=00 ===")
maps = {}
for e1 in BITS2:
    for p1 in PERM2:
        m = tuple(sorted(sig_map(e1, p1).items()))
        maps.setdefault(m, []).append((e1, p1))
total = len(maps)
d2maps = {m: v for m, v in maps.items() if dict(m)[(0, 0)] != (0, 0)}
print("total distinct affine maps: %d | with sigma(00)!=00: %d (draft claims 5)"
      % (total, len(d2maps)))
for m, v in sorted(d2maps.items()):
    print("  map", dict(m), "realized by", v)

print("\n=== (c) fixed points of all six eps2!=0 tau maps ===")
for e2 in BITS2:
    if e2 == (0, 0):
        continue
    for p2 in PERM2:
        tau = {t: tuple(perm(p2, xorb(e2, t))) for t in BITS2}
        fixed = [t for t in BITS2 if tau[t] == t]
        print("  eps2=%s pi2=%s fixed points: %s" % (e2, p2, fixed))

print("\n=== (d) W1: hand-built D2.ii instance ===")
W1 = net_D((F(1), F(1)),
           [((F(-1), F(-1)), F(7)), ((F(1), F(-1)), F(0))], (1, 0))
A, hits = enumerate_hits(W1)
print("in-class: True | eps2!=0 T1+T2 hits: %d" % len(hits))
for s in BITS2:
    tbl = {t: A["paths"].get((s, t)) for t in BITS2}
    print("  B_%s = %s" % (s, {k: v for k, v in tbl.items() if v is not None}))
for h in hits:
    sm = sig_map(h[0], h[1])
    tau = {t: tuple(perm(h[3], xorb(h[2], t))) for t in BITS2}
    print("  hit eps1=%s pi1=%s eps2=%s pi2=%s | sigma(00)=%s | tau=%s"
          % (h[0], h[1], h[2], h[3], sm[(0, 0)], tau))
print("  duplicate lam:", dup_lam(W1))
print("  |T0| (B_00 2-set size):",
      sum(1 for t in BITS2 if A["paths"].get(((0, 0), t)) == 2))

print("\n=== (e) sigma=id both-cutting (T6 rows + fresh instance) ===")
T6 = net_D((F(1), F(1)),
           [((F(2), F(1)), F(-2)), ((F(-1), F(-2)), F(2))], (1, 0))
FR = net_D((F(1), F(1)),
           [((F(-1), F(0)), F(1)), ((F(1), F(2)), F(-2))], (1, 0))
for name, net, desc in (("T6", T6, "lambda62 both-cutting witness"),
                        ("FR", FR, "fresh both-cutting, different root order")):
    A, hits = enumerate_hits(net)
    idhits = [h for h in hits if sig_map(h[0], h[1])[(0, 0)] == (0, 0)
              and sig_map(h[0], h[1])[(0, 1)] == (0, 1)
              and sig_map(h[0], h[1])[(1, 0)] == (1, 0)
              and sig_map(h[0], h[1])[(1, 1)] == (1, 1)]
    print("%s (%s): eps2!=0 hits: %d | sigma=id hits: %d | hits: %s"
          % (name, desc, len(hits), len(idhits), hits))

print("\n=== (f) B2/D1 duplicate flags (from the frozen probe instances) ===")
B2 = net_D((F(1), F(1)),
           [((F(-1, 3), F(0)), F(1)), ((F(1, 3), F(0)), F(-1))], (1, 0))
D1i = net_D((F(1), F(1)),
            [((F(-1), F(0)), F(1)), ((F(1), F(0)), F(-1))], (1, 0))
print("B2 lam:", dup_lam(B2), "| D1 lam:", dup_lam(D1i))
print("\nDONE")
