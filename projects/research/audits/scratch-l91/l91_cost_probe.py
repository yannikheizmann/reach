#!/usr/bin/env python3
"""λ91 cost probe (Claim-A census prereg, DRAFT lane; NON-census: timing +
expected-value probes only). Pre-registered checks:
  (a) per-cell cost of the census inner loop (structure() + the 48-tuple
      T1+T2 hit enumeration) on a deterministic sample of grid cells;
  (b) projection to the full registered grid product;
  (c) W1-negative control probe: same-sign zero-bias row ((1,1);0) —
      expect ZERO D2.ii hits (l79 (v) hand claim, machine-checked here);
  (d) W1 re-derivation from the registered literals (calibration sanity;
      must reproduce l79's section (d) exactly: 2 hits, blocks, lam None).
Exact Fractions; CPU-only; no randomness; no writes outside scratch-l91/.
"""
import importlib.util, itertools, os, time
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

# --- the registered grid axes (draft default; see prereg §1) ---
WVALS = [F(x) for x in (-2, -1, F(-1, 2), 0, F(1, 2), 1, 2)]
CVALS = [F(x) for x in (-7, -2, -1, 0, 1, 2, 7)]
B1 = (F(1), F(1))

rows = []
for w1 in WVALS:
    for w2 in WVALS:
        for c in CVALS:
            rows.append(((w1, w2), c))
print("per-row configs:", len(rows))
print("full ordered product:", len(rows) ** 2)
print("row-swap-quotient product:", len(rows) * (len(rows) + 1) // 2)

# --- (a)+(b): deterministic evenly-spaced sample of cells, timed ---
SAMPLE = 240
step = max(1, len(rows) ** 2 // SAMPLE)
cells = []
i = 0
while len(cells) < SAMPLE:
    a, b = divmod(i * step, len(rows))
    if a >= len(rows):
        break
    cells.append((rows[a], rows[b]))
    i += 1
print("sample cells:", len(cells))

t0 = time.perf_counter()
per = []
for (ra, rb) in cells:
    t1 = time.perf_counter()
    net = net_D(B1, [ra, rb], (1, 0))
    A, hits = enumerate_hits(net)
    per.append(time.perf_counter() - t1)
total = time.perf_counter() - t0
per.sort()
n = len(per)
print("per-cell seconds: min %.6f | median %.6f | p90 %.6f | max %.6f"
      % (per[0], per[n // 2], per[int(0.9 * n)], per[-1]))
print("sample total: %.3f s over %d cells => %.4f s/cell avg"
      % (total, n, total / n))
full = len(rows) ** 2
print("projection full ordered product: %.0f s (~%.1f min) serial 1-CPU"
      % (total / n * full, total / n * full / 60))
q = len(rows) * (len(rows) + 1) // 2
print("projection row-swap quotient: %.0f s (~%.1f min)"
      % (total / n * q, total / n * q / 60))

# --- (c): W1-negative control: same-sign zero-bias row ---
NEG = net_D(B1, [((-1, -1), 7), ((1, 1), 0)], (1, 0))
A, hits = enumerate_hits(NEG)
d2neg = [h for h in hits
         if not (h[0] == (0, 0) and h[1] == (0, 1))]
print("W1-negative ((1,1);0 zero-bias same-sign row): hits: %d" % len(hits))
for h in hits:
    print("   hit", h)
print("   (l79 (v) expects: no D2.ii hit; any hit must be D1a-family "
      "(sigma(00)=00) or exempt)")

# --- (d): W1 re-derivation (calibration sanity) ---
W1 = net_D(B1, [((-1, -1), 7), ((1, -1), 0)], (1, 0))
A, hits = enumerate_hits(W1)
print("W1: eps2!=0 hits: %d (expect 2)" % len(hits))
for s in BITS2:
    tbl = {t: A["paths"].get((s, t)) for t in BITS2}
    print("  B_%s = %s" % (s, {k: v for k, v in tbl.items() if v is not None}))
print("  duplicate lam:", dup_lam(W1), "(expect None)")
print("  |T0|:", sum(1 for t in BITS2 if A["paths"].get(((0, 0), t)) == 2),
      "(expect 2)")
for h in hits:
    sm = {s: tuple(perm(h[1], xorb(h[0], s))) for s in BITS2}
    print("  hit", h, "| sigma(00) =", sm[(0, 0)])
print("DONE")
