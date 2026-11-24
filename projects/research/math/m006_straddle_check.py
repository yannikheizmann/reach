#!/usr/bin/env python3
"""M006 §9 machine check: the straddle example f = max(0, x2, x3)
= sigma(x2)+sigma(x3-sigma(x2)), exact arithmetic, d=2 (inputs
named (x2,x3) to match the note's conventions).

Verifies:
  (1) the net identity  sigma(x2)+sigma(x3-sigma(x2)) == max
      at generic samples;
  (2) pieces = 3 with terms {0, x2, x3};
  (3) wall hyperplanes = 3: {x2=0}, {x3=0}, {x2=x3};
  (4) realized strict-sign patterns over the 3 wall hyperplanes = 6
      (vs 3 pieces): the straddle — the x2-piece realizes patterns
      (+,-,+) and (+,+,+); the x3-piece (+,+,-) and (-,+,-); the
      0-piece (-,-,+) and (-,-,-);
  (5) a 4-leaf adaptive tree is exact at all generic samples and
      its leaf regions each lie inside one piece (leaf count 4 >
      #pieces 3, and < oblivious patterns 6).

Corroboration of the §9 proofs; the proofs need no machine input.
"""
from fractions import Fraction as F
from itertools import product

def sigma(v):
    return v if v > 0 else F(0)

def f_net(a, b):
    """max(0, a, b) as a 2-layer ReLU net (identity verified below):
    sigma(a) + sigma(b - sigma(a))."""
    return sigma(a) + sigma(b - sigma(a))

def f_max(a, b):
    return max(F(0), a, b)

def term_of(a, b):
    """The affine term of f at a generic point (all relevant
    hyperplanes avoided)."""
    if a < 0 and b < 0:
        return ("0", F(0))
    if a >= 0 and a >= b:
        return ("x2", a)
    return ("x3", b)

def pattern(a, b):
    """Strict signs over the three wall hyperplanes
    {x2=0}, {x3=0}, {x2=x3}."""
    return (1 if a > 0 else 0, 1 if b > 0 else 0,
            1 if a - b > 0 else 0)

def tree_eval(a, b):
    """4-leaf tree: root x2>=0; then x3>=0 (no-branch) resp.
    x2-x3>=0 (yes-branch)."""
    if a >= 0:
        if a - b >= 0:
            return a            # leaf x2
        return b                # leaf x3 (beta)
    else:
        if b >= 0:
            return b            # leaf x3 (alpha)
        return F(0)             # leaf 0

def main():
    vals = [F(2 * i + 1, 1) for i in range(-6, 6)]  # odd ints -11..11
    pts = [(a, b) for a in vals for b in vals
           if a != 0 and b != 0 and a - b != 0]    # generic only
    fails = 0
    n = 0
    # (1) identity
    for (a, b) in pts:
        n += 1
        if f_net(a, b) != f_max(a, b):
            fails += 1
            print("FAIL identity", a, b)
    # (2) pieces/terms
    terms = {term_of(a, b)[0] for (a, b) in pts}
    if terms != {"0", "x2", "x3"}:
        fails += 1
        print("FAIL terms", terms)
    # (3)+(4) patterns per piece
    pat_by_term = {}
    for (a, b) in pts:
        t = term_of(a, b)[0]
        pat_by_term.setdefault(t, set()).add(pattern(a, b))
    expect = {"0": {(0, 0, 1), (0, 0, 0)},
              "x2": {(1, 0, 1), (1, 1, 1)},
              "x3": {(1, 1, 0), (0, 1, 0)}}
    for t in expect:
        if pat_by_term.get(t, set()) != expect[t]:
            fails += 1
            print("FAIL patterns", t, pat_by_term.get(t))
    n_pat = sum(len(v) for v in pat_by_term.values())
    # (5) tree exact + leaf-region-in-piece
    for (a, b) in pts:
        n += 1
        if tree_eval(a, b) != f_max(a, b):
            fails += 1
            print("FAIL tree", a, b, tree_eval(a, b), f_max(a, b))
    # leaf regions within pieces (generic-sample check)
    leaf_piece = {}
    ok = True
    for (a, b) in pts:
        if a >= 0:
            leaf = "x2" if a - b >= 0 else "x3b"
        else:
            leaf = "x3a" if b >= 0 else "0"
        t = term_of(a, b)[0]
        if leaf_piece.setdefault(leaf, t) != t:
            ok = False
            print("FAIL leaf spans pieces", leaf)
    if not ok:
        fails += 1
    print(f"generic sample points: {len(pts)}")
    print(f"identity+tree checks: {n}, fails: {fails}")
    print(f"terms: {sorted(terms)}  -> pieces: 3")
    print(f"realized patterns: {n_pat} (expected 6) vs pieces 3")
    print(f"patterns per piece: { {t: sorted(v) for t, v in pat_by_term.items()} }")
    print(f"straddle confirmed: {n_pat} > 3 pieces; tree leaves: 4; "
          f"oblivious table: 6")
    print("M006 §9 check:", "PASS" if fails == 0 and n_pat == 6
          else "FAIL")

if __name__ == "__main__":
    main()
