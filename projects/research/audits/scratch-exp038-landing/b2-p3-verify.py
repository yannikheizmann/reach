#!/usr/bin/env python3
"""B2 follow-up: extract and independently verify the P3 expression."""
import importlib.util
from fractions import Fraction as F
from itertools import combinations

PATH = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-028-hinge-expansions/run_fc1.py")
spec = importlib.util.spec_from_file_location("fc1", PATH)
fc1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc1)

def mk(a1, a2, c):
    return {"form": (F(a1), F(a2), F(c)), "cl": (F(a1), F(a2), F(c)),
            "tag": "probe"}
FORMS = [mk(1, 0, 0), mk(0, 1, 0), mk(1, 1, 0), mk(1, -1, 0)]

def sval(f, s, x):
    (a1, a2, c) = f["form"]
    return s * (a1 * x[0] + a2 * x[1] + c)
def atom_val_ext(a, x):
    k = a["kind"]
    if k == "c": return F(1)
    if k == "x1": return x[0]
    if k == "x2": return x[1]
    if k == "s1": return max(F(0), sval(a["f"], a["s"], x))
    return max(F(0), sval(a["f1"], a["s1"], x), sval(a["f2"], a["s2"], x))

atoms_ext = [{"kind": "c"}, {"kind": "x1"}, {"kind": "x2"}]
for f in FORMS:
    for s in (1, -1):
        atoms_ext.append({"kind": "s1", "f": f, "s": s})
for fi, fj in combinations(FORMS, 2):
    for s1 in (1, -1):
        for s2 in (1, -1):
            atoms_ext.append({"kind": "s2", "f1": fi, "s1": s1,
                              "f2": fj, "s2": s2})

def sig(a):
    k = a["kind"]
    if k == "c": return "1"
    if k == "x1": return "x1"
    if k == "x2": return "x2"
    def fs(f, s):
        (a1, a2, c) = f["form"]
        return f"{'+' if s>0 else '-'}({a1}x1+{a2}x2+{c})"
    if k == "s1": return f"max(0{fs(a['f'], a['s'])})"
    return f"max(0{fs(a['f1'], a['s1'])}{fs(a['f2'], a['s2'])})"

base = [(12, 5), (5, 12), (-5, 12), (-12, 5), (-12, -5), (-5, -12),
        (5, -12), (12, -5)]
samples = []
for (a, b) in base:
    for k in (1, 2, 3):
        samples.append((F(a * k), F(b * k)))
    samples.append((F(a + b), F(b)))
    samples.append((F(a), F(a + b)))

# full solve with back-substitution to GET a solution vector
n = len(atoms_ext)
M = [[atom_val_ext(a, x) for a in atoms_ext] + [max(F(0), x[0], x[1])]
     for x in samples]
rows = len(M)
r = 0
piv_cols = []
for col in range(n):
    piv = None
    for i in range(r, rows):
        if M[i][col] != 0:
            piv = i; break
    if piv is None: continue
    M[r], M[piv] = M[piv], M[r]
    pv = M[r][col]
    M[r] = [v / pv for v in M[r]]
    for i in range(rows):
        if i != r and M[i][col] != 0:
            f = M[i][col]
            M[i] = [vi - f * vr for vi, vr in zip(M[i], M[r])]
    piv_cols.append(col)
    r += 1
    if r == rows: break
# check consistency
incons = any(all(v == 0 for v in M[i][:n]) and M[i][n] != 0
             for i in range(rows))
print("inconsistent:", incons, "| rank:", r)
# particular solution: free vars = 0
sol = [F(0)] * n
for idx, col in enumerate(piv_cols):
    sol[col] = M[idx][n]
print("\nExpression (nonzero coefficients):")
for a, c in zip(atoms_ext, sol):
    if c != 0:
        print(f"  {c!s:>8} * {sig(a)}")

# independent verification at 24 FRESH rational points (not in sample set)
fresh = []
for (a, b) in [(7, 3), (3, 7), (-3, 7), (-7, 3), (-7, -3), (-3, -7),
               (3, -7), (7, -3), (13, 2), (2, 13), (9, 1), (1, 9),
               (11, 8), (8, 11), (6, 5), (5, 6), (10, 4), (4, 10)]:
    fresh.append((F(a), F(b)))
    fresh.append((F(a + b), F(b - a)))
bad = 0
for x in fresh:
    lhs = sum(c * atom_val_ext(a, x) for a, c in zip(atoms_ext, sol))
    rhs = max(F(0), x[0], x[1])
    if lhs != rhs:
        bad += 1
        print(f"MISMATCH at {x}: combo={lhs} target={rhs}")
print(f"\nfresh-point verification: {len(fresh)} points, {bad} mismatches")
