#!/usr/bin/env python3
"""B2 coincidence probe (seconds-scale, exact rational arithmetic).

QUESTION (preregistration blocker B2, staged 2026-11-20): does the
programme's registered K<=2 hinge-product atom vocabulary COINCIDE with
the external "arity<=2 maxima" vocabulary (Mukherjee-Basu 2017 Prop 2.2 /
HBDS NeurIPS 2021 / KMPS AAECC 2025)?

Registered atoms (frozen build_atoms, experiments/exp-028-hinge-
expansions/run_fc1.py:185-231, imported by exp-037/038/047):
  1, x1, x2, singles sigma(s*l), pairs sigma(s1*li)*sigma(s2*lj)
  (distinct canonical lines, all sign variants).
External atoms (arity<=2 maxima over the same form list):
  max(0, l), max(0, s1*li, s2*lj) (all sign variants, incl. repeated
  lines for arity-2 with one form? -> distinct i<j AND i=j allowed
  for arity-2 requires two forms; use i<j only, plus arity-1 singles).

Witness (KMPS/HBDS/Mukherjee-Basu): max(0, x1, x2) on R^2, whose own
library L = {x1, x2} plus the dual-pair crossing forms through their
crossing (the origin): n1+n2 = (1,1), n1-n2 = (1,-1). So L has 4 forms:
  x1=0 (n=(1,0),c=0), x2=0 (n=(0,1),c=0), x1+x2=0, x1-x2=0.

PROBES:
  P1: is max(0,x1,x2) in OUR registered span over L?  (exact solve)
  P2: is sigma(x1)*sigma(x2) (our atom) in the EXTERNAL 2-max span
      over L?  (it is quadratic on a full cell; external combos are
      linear per cell -> expect NO, verified by 3-point restriction)
  P3 (control): is max(0,x1,x2) in the EXTERNAL 2-max span over L?
      (with duals added, i.e. does the unrestricted negative survive
      even the enriched external vocabulary at this grade? The
      KMPS theorem says arity-2 maxima over UNRESTRICTED affine
      forms never express it -- the duals are still just affine
      forms, so expect NO; a YES would be a red flag for our
      understanding of their theorem.)

Verdict logic: P1 NO + P2 NO => the two vocabularies are genuinely
DIFFERENT families => no coincidence => B2 resolves "no coincidence"
(first-hand; lambda74 audits adversarially). P1 YES would be a
striking positive finding (dual-pair forms rescue the KMPS witness
at K<=2 in OUR vocabulary) and must go to the landing adjudication.
"""
import importlib.util
from fractions import Fraction as F
from itertools import combinations

PATH = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-028-hinge-expansions/run_fc1.py")
spec = importlib.util.spec_from_file_location("fc1", PATH)
fc1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc1)

# forms: (a1, a2, c) with 'cl' canonical line key as fc1 expects
def mk(a1, a2, c):
    cl = (F(a1), F(a2), F(c))
    return {"form": (F(a1), F(a2), F(c)), "cl": cl, "tag": "probe"}

FORMS = [mk(1, 0, 0), mk(0, 1, 0), mk(1, 1, 0), mk(1, -1, 0)]

def target_max(x):
    x1, x2 = x
    return max(F(0), x1, x2)

# ---- our registered atoms via the frozen machinery ----
atoms_ours = fc1.build_atoms(FORMS)
def atom_val_ours(a, x):
    return fc1.atom_value(a, (F(x[0]), F(x[1])))

# ---- external arity<=2 max atoms over the same forms ----
def sval(f, s, x):
    (a1, a2, c) = f["form"]
    return s * (a1 * x[0] + a2 * x[1] + c)
def atom_val_ext(a, x):
    if a["kind"] == "c":
        return F(1)
    if a["kind"] == "x1":
        return x[0]
    if a["kind"] == "x2":
        return x[1]
    if a["kind"] == "s1":            # arity-1 max
        return max(F(0), sval(a["f"], a["s"], x))
    # arity-2 max
    return max(F(0), sval(a["f1"], a["s1"], x), sval(a["f2"], a["s2"], x))

atoms_ext = [{"kind": "c"}, {"kind": "x1"}, {"kind": "x2"}]
for f in FORMS:
    for s in (1, -1):
        atoms_ext.append({"kind": "s1", "f": f, "s": s})
for fi, fj in combinations(FORMS, 2):
    if fi["cl"] == fj["cl"]:
        continue
    for s1 in (1, -1):
        for s2 in (1, -1):
            atoms_ext.append({"kind": "s2", "f1": fi, "s1": s1,
                              "f2": fj, "s2": s2})

# ---- sample points: 8 cones of the 4-line arrangement, 5 per cone ----
base = [(12, 5), (5, 12), (-5, 12), (-12, 5), (-12, -5), (-5, -12),
        (5, -12), (12, -5)]
samples = []
for (a, b) in base:
    for k in (1, 2, 3):
        samples.append((F(a * k), F(b * k)))
    samples.append((F(a + b), F(b)))      # generic perturbation, still
    samples.append((F(a), F(a + b)))      # strictly inside the same cone
# note: cones are bounded by the four lines; the chosen points are all
# strictly inside their cone by construction (|a|,|b| >= 5, ratios not
# equal to 1).

def solve_exact(A, t):
    """Exact consistency of A c = t (A: list of rows of Fractions).
    Returns (consistent, rank). Gaussian elimination over Q."""
    n = len(A[0])
    M = [row[:] + [tv] for row, tv in zip(A, t)]
    rows = len(M)
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, rows):
            if M[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][col]
        M[r] = [v / pv for v in M[r]]
        for i in range(rows):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                M[i] = [vi - f * vr for vi, vr in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    # inconsistent iff some row is 0...0 | nonzero
    for i in range(rows):
        if all(v == 0 for v in M[i][:n]) and M[i][n] != 0:
            return (False, r)
    return (True, r)

def probe(name, atom_list, valuer, target):
    A = [[valuer(a, x) for a in atom_list] for x in samples]
    t = [target(x) for x in samples]
    ok, rank = solve_exact(A, t)
    print(f"{name}: consistent={ok} (rank {rank}, atoms {len(atom_list)}, "
          f"samples {len(samples)})")
    return ok

print("== B2 coincidence probe (witness max(0,x1,x2), "
      "L = {x1, x2, x1+x2, x1-x2}) ==")
print(f"our atoms: {len(atoms_ours)}; external atoms: {len(atoms_ext)}")
p1 = probe("P1: max(0,x1,x2) in OUR registered span?",
           atoms_ours, atom_val_ours, target_max)
p2 = probe("P2: our atom sigma(x1)sigma(x2) in EXTERNAL 2-max span?",
           atoms_ext, atom_val_ext,
           lambda x: max(F(0), x[0]) * max(F(0), x[1]))
p3 = probe("P3 (control): max(0,x1,x2) in EXTERNAL 2-max span?",
           atoms_ext, atom_val_ext, target_max)
print()
if (not p1) and (not p2):
    print("VERDICT: NO COINCIDENCE — the registered hinge-product "
          "vocabulary and the external arity<=2-max vocabulary are "
          "genuinely different families (neither contains the "
          "other's witness). B2 resolves negative; F-38.1's "
          "restricted-dictionary negative is NOT the KMPS "
          "unrestricted negative in disguise at this grade.")
elif p1:
    print("VERDICT: P1 YES — dual-pair forms RESCUE the KMPS witness "
          "in our vocabulary at K<=2. Striking; goes to adjudication.")
else:
    print("VERDICT: mixed — inspect P2/P3 before concluding.")
