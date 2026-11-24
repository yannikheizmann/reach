#!/usr/bin/env python3
"""λ74 comparand toy probe — MAIN-AGENT LIGHT PROBE (2026-11-20).

Sanctioned seconds-scale exact-arithmetic probe (CPU policy). NOT
part of any registered census; toy arrangements only (no LCG
cohort net is touched — no registered outcome is pre-computed).
Filed as scratch INPUT for λ74's item (iii)/(v) scope: do the
K≤2 hinge-product atom families relate to the classical l_S
subset-product bases (Ardila–Postnikov Thm 4.18 line, [C-29..31])?

MEASUREMENT ONLY — no adjudication. Per toy arrangement:
  (a) grid rank of the K≤2 hinge atom family (frozen fc1
      machinery, distinct-line rule, 1/8 grid, exact Fractions);
  (b) grid rank of the DEGREE≤2 l_S polynomial family
      {1} ∪ {l_i} ∪ {l_i l_j} on the same grid (the classical
      subset-product span, degrees ≤ 2);
  (c) grid rank of K=1 only ({1,x,y} ∪ hinge singles);
  (d) #cones of the central arrangement (2n for n concurrent
      lines) / #cells for affine toys (reported from the wall
      machinery count is overkill — recorded as 2n for central
      toys only, marked as such);
  (e) Tutte polynomial of the concurrency matroid U_{2,n} via the
      verified all-subsets Whitney rank form
      T = Σ_{A⊆E} (x−1)^{r(E)−r(A)} (y−1)^{|A|−r(A)},
      self-tested against the known T(U_{2,3}) = x²+x+y and
      T(U_{2,2})... (U_{2,2} is two parallels: r(E)=2; subsets:
      ∅:(x−1)^2, {1},{2}:(x−1)^1 each, {12}:(y−1)^0 → (x−1)^2
      +2(x−1)+1 = x^2 → T = x^2, the known parallel-pair value).
"""
import importlib.util, os
from fractions import Fraction as F
from itertools import combinations

E028 = ("/Users/yannikheizmann/github/research/"
        "experiments/exp-028-hinge-expansions")

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))

def rank(M):
    M = [row[:] for row in M]
    rows, cols = len(M), len(M[0])
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    return r

def tutte_U2(n):
    """All-subsets Whitney rank form for U_{2,n}; returns a dict
    {(a,b): count} meaning coefficient of (x-1)^a (y-1)^b."""
    T = {}
    for k in range(n + 1):
        for S in combinations(range(n), k):
            rS = min(k, 2)
            a, b = 2 - rS, k - rS
            T[(a, b)] = T.get((a, b), 0) + 1
    return T

def tutte_str(T):
    return " + ".join("%d*(x-1)^%d*(y-1)^%d" % (c, a, b)
                      for (a, b), c in sorted(T.items()))

def tutte_eval(T, x, y):
    return sum(c * (x - 1) ** a * (y - 1) ** b
               for (a, b), c in T.items())

# --- Tutte self-tests (known values) ---
T22, T23, T24 = tutte_U2(2), tutte_U2(3), tutte_U2(4)
assert tutte_eval(T22, 2, 2) == 4  # (x-1)^2+2(x-1)+1 = 4 at x=2
# T(U_{2,2}) = x^2: check T(3,5) == 9 and T(0,0) == 1
assert tutte_eval(T22, 3, 5) == 9, tutte_eval(T22, 3, 5)
# T(U_{2,3}) = x^2+x+y: check T(2,1)=7, T(1,1)=3, T(0,2)=2
t23 = lambda x, y: tutte_eval(T23, x, y)
assert (t23(2, 1), t23(1, 1), t23(0, 2)) == (7, 3, 2), \
    (t23(2, 1), t23(1, 1), t23(0, 2))
print("Tutte self-tests PASS: T(U22)=x^2, T(U23)=x^2+x+y")
print("T(U_2,4) =", tutte_str(T24))
# T(U_{2,4}) known: x^3 + 2x^2 + x + y? verify via (1,1) = #bases = 6
print("  T24(1,1) =", tutte_eval(T24, 1, 1), "(#bases, expect 6)")

def hinge_atoms(forms):
    kept = [{"form": f, "cl": str(f), "tag": str(f)} for f in forms]
    return fc1.build_atoms(kept)

def poly_rows(forms, pts):
    """Degree<=2 l_S family: 1; each l_i; each l_i*l_j (i<j)."""
    def L(f, p):
        (a1, a2, c) = f
        return a1 * p[0] + a2 * p[1] - c
    fam = [("1", lambda p: F(1))]
    fam += [("l%d" % i, (lambda f: (lambda p: L(f, p)))(f))
            for i, f in enumerate(forms)]
    fam += [("l%dl%d" % (i, j),
             (lambda fi, fj: (lambda p: L(fi, p) * L(fj, p)))(forms[i], forms[j]))
            for i, j in combinations(range(len(forms)), 2)]
    return [[g(p) for (_, g) in fam] for p in pts], [nm for nm, _ in fam]

def probe(name, forms, central):
    kept = [{"form": f, "cl": str(f), "tag": str(f)} for f in forms]
    atoms = fc1.build_atoms(kept)
    pts = fc1.grid_points(F(-4), F(4), F(1, 8))
    Mh = [[fc1.atom_value(a, p) for a in atoms] for p in pts]
    Mp, names = poly_rows(forms, pts)
    # K=1 subrank: affine + singles only
    singles = [a for a in atoms if a["kind"] in ("c", "x1", "x2", "s")]
    M1 = [[fc1.atom_value(a, p) for a in singles] for p in pts]
    print("%s:" % name)
    print("  %d forms; atoms=%d (K<=2), K=1 atoms=%d, l_S(deg<=2)=%d"
          % (len(forms), len(atoms), len(singles), len(names)))
    print("  ranks: K<=2 hinge=%d | K=1=%d | l_S deg<=2=%d"
          % (rank(Mh), rank(M1), rank(Mp)))
    if central:
        n = len(forms)
        print("  central arrangement: 2n cones = %d; Tutte U_{2,%d} = %s"
              % (2 * n, n, tutte_str(tutte_U2(n))))
        print("  Ardila-Postnikov dims from T: Hilb(C_{A,k};q) for"
              " k in {0,-1,-2} = T(1+q,1/q... ) [left to λ74: the"
              " closed-form evaluations are in [C-30] Thm 4.17]")

probe("toy-3-concurrent (x=0,y=0,x+y=0)",
      [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(1), F(1), F(0))],
      central=True)
probe("toy-4-concurrent (+ x-y=0)",
      [(F(1), F(0), F(0)), (F(0), F(1), F(0)),
       (F(1), F(1), F(0)), (F(1), F(-1), F(0))],
      central=True)
probe("toy-general-position-3 (affine, no concurrency)",
      [(F(1), F(0), F(1)), (F(0), F(1), F(2)),
       (F(1), F(1), F(-1))],
      central=False)
probe("toy-2-near-parallel",
      [(F(1), F(0), F(0)), (F(1), F(0), F(1, 4))],
      central=False)
print("probe done — measurements only; no adjudication (λ74 scope).")
