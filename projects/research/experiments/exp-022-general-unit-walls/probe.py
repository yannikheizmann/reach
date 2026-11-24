#!/usr/bin/env python3
"""exp-022 PROBE (pre-registration; exploratory only).

M005 Remark 3's open part: the QDADD phase-diagram wall inventory
(edge |delta|=2|w|; corner delta=2nu+2|w|; reader-sign nu=0 with
the zero-form bloom; exp-020 d=3: corners move and split, no new
strength type) was computed for DESIGNED level-1 units (w.x1, x2).
Question: does the inventory persist for GENERIC level-1 units,
and do unit degeneracies (parallel / coincident rows) constitute
NEW wall types?

Probe steps (this file):
  S0 smoke: build a generic-unit [2,2,3,1] net, compute the exp-015
     structure machinery (dims1 / joint dims / FD terms), verify it
     runs and returns a table_key.
  S1 (delta, nu) scan at one generic unit pair: cluster table_keys;
     detect class changes along delta-lines and nu-lines.
  S2 unit-degeneracy line: rotate r2 toward r1 (parallel), watch
     for class changes.

Exact Fractions; CPU-only; no randomness. Exploratory: NO
registered predictions here (registration comes after, with the
probe's observed structure as its design input).
"""
import importlib.util
import os
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))

spec7 = importlib.util.spec_from_file_location("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e7 = importlib.util.module_from_spec(spec7)
spec7.loader.exec_module(e7)


def _load015():
    p = os.path.normpath(os.path.join(HERE, "..", "exp-015-admissible-sign-census"))
    s = importlib.util.spec_from_file_location("run_exp015", os.path.join(p, "run_exp015.py"))
    m = importlib.util.module_from_spec(s)
    import sys
    sys.modules["run_exp015"] = m
    s.loader.exec_module(m)
    return m

L = _load015()
rp = L.rp


def net_gen(a1, b1, a2, b2, d1, d2, nu):
    """[2,2,3,1] with GENERIC level-1 rows (a1,b1), (a2,b2) and biases
    d1, d2; the nu-family reader at level 2; out (1,-1,1)."""
    return rp.Net([2, 2, 3, 1], [
        ([[F(a1), F(b1)], [F(a2), F(b2)]], [F(d1), F(d2)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def key_of(net):
    st = L.structure(net)
    return L.table_key(st), st


def struct_key(st):
    """Structural (drift-free) key: dims, feasibility, FD set, and
    the FD terminal MERGE PARTITION (which FD paths share a
    terminal state), ignoring the terminal keys' coefficients
    (which drift continuously with the unit rows)."""
    fd = sorted(st["fd"])
    idx = {p: i for i, p in enumerate(fd)}
    groups = {}
    for p in fd:
        tk = st["terms"][p]
        groups.setdefault(tk, set()).add(idx[p])
    part = tuple(sorted(tuple(sorted(g)) for g in groups.values()))
    return (
        tuple(sorted((str(s), str(st["dims1"][s])) for s in st["dims1"])),
        tuple(sorted((str(s), str(t), str(st["paths"][(s, t)]))
                     for (s, t) in st["paths"])),
        tuple(str(p) for p in fd),
        part,
    )


def main():
    # S0 smoke
    net = net_gen(1, 1, 1, -1, -3, 0, 1)
    k, st = key_of(net)
    print("S0 smoke OK: n1,n2 =", st["n1"], st["n2"],
          "dims1 =", dict(st["dims1"]),
          "raw k2-states =", st["raw"], "fdk2 =", st["fdk2"])
    print("   table_key hash:", hash(k) % 100000)

    # S1 (d1, nu) scan with generic units r1=(1,1), r2=(1,-1), d2=0
    DS = [F(x) for x in ("-7", "-5", "-4", "-3", "-2", "-3/2", "-1",
                         "-1/2", "0", "1/2", "1", "3/2", "2", "3",
                         "4", "5", "7")]
    NUS = [F(x) for x in ("-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2")]
    classes = defaultdict(list)
    for d1 in DS:
        for nu in NUS:
            k, _ = key_of(net_gen(1, 1, 1, -1, d1, 0, nu))
            classes[k].append((d1, nu))
    print(f"\nS1: generic units r1=(1,1) r2=(1,-1): "
          f"{len(classes)} table-classes over {len(DS)*len(NUS)} points")

    # wall detection along d1-lines (fixed nu): consecutive class changes
    events = []
    for nu in NUS:
        prev = None
        for d1 in DS:
            k, _ = key_of(net_gen(1, 1, 1, -1, d1, 0, nu))
            if prev is not None and k != prev[0]:
                events.append((prev[1], d1, nu))
            prev = (k, d1)
    print(f"S1 wall events along d1-lines: {len(events)}")
    for (a, b, nu) in events[:40]:
        print(f"   class change across d1 in ({a},{b}] at nu={nu}")

    # S2 unit-degeneracy line: rotate r2 = (1, -1+t) toward r1 = (1,1)
    # (parallel at t=2); fixed d1=-3, nu=1, d2=0
    TS = [F(x) for x in ("0", "1/2", "1", "3/2", "2", "5/2", "3")]
    s2_classes = []
    for t in TS:
        k, st = key_of(net_gen(1, 1, 1, -1 + t, -3, 0, 1))
        s2_classes.append((t, k, st["raw"], st["fdk2"]))
    print(f"\nS2 unit-degeneracy scan (r2=(1,-1+t), t in {list(TS)}):")
    for (t, k, raw, fdk2) in s2_classes:
        print(f"   t={t}: class {hash(k)%100000}, raw={raw}, fdk2={fdk2}")
    changes = sum(1 for i in range(1, len(s2_classes))
                  if s2_classes[i][1] != s2_classes[i-1][1])
    print(f"S2 class changes along the rotation: {changes}")

    # S2b: the same rotation with the STRUCTURAL key (drift-free)
    s2b = []
    for t in TS:
        _, st = key_of(net_gen(1, 1, 1, -1 + t, -3, 0, 1))
        s2b.append((t, struct_key(st), st["raw"], st["fdk2"]))
    for (t, k, raw, fdk2) in s2b:
        print(f"   [struct] t={t}: class {hash(k)%100000}, raw={raw}, "
              f"fdk2={fdk2}")
    schanges = [(s2b[i-1][0], s2b[i][0])
                for i in range(1, len(s2b)) if s2b[i][1] != s2b[i-1][1]]
    print(f"S2b STRUCTURAL changes along the rotation: {schanges}")

    # S3: exact wall-location bisection on the d1-line at fixed nu
    # (Fraction bisection; the class is table_key-constant on open
    # intervals, walls are where it flips)
    def wall_bounds(nu, lo, hi, depth=18):
        klo, _ = key_of(net_gen(1, 1, 1, -1, lo, 0, nu))
        khi, _ = key_of(net_gen(1, 1, 1, -1, hi, 0, nu))
        if klo == khi:
            return None
        for _ in range(depth):
            mid = (lo + hi) / 2
            km, _ = key_of(net_gen(1, 1, 1, -1, mid, 0, nu))
            if km == klo:
                lo = mid
            else:
                hi = mid
        return (lo, hi)

    print("\nS3 exact wall bounds (d1-line bisection):")
    for nu in (F(-1), F(0), F(1), F(1, 2), F(3, 2), F(2)):
        walls = []
        for (a, b) in ((-7, -4), (-4, 0), (0, 4), (4, 5), (5, 7)):
            w = wall_bounds(nu, F(a), F(b))
            if w:
                walls.append(w)
        print(f"   nu={nu}: {[(str(x), str(y)) for (x, y) in walls]}")

    # S4: dupe broken (level-2 rows (1,-nu1),(1,-nu2)), axis
    # level-1, d1=-3 (unit 1 dead): struct classes over the
    # (nu1,nu2) grid; dupe-line and off-diagonal-line scans.
    def net_nodupe(nu1, nu2, d1=F(-3)):
        return rp.Net([2, 2, 3, 1], [
            ([[F(1), F(0)], [F(0), F(1)]], [F(d1), F(0)]),
            ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
             [F(0), F(0), F(0)]),
            ([[F(1), F(-1), F(1)]], [F(0)]),
        ])

    def nod_sk_full(nu1, nu2):
        _, st = key_of(net_nodupe(nu1, nu2))
        return struct_key(st), st

    NUS = [F(x) for x in ("-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2")]
    nod_classes = defaultdict(list)
    for nu1 in NUS:
        for nu2 in NUS:
            k, _ = nod_sk_full(nu1, nu2)
            nod_classes[k].append((nu1, nu2))
    print(f"\nS4 no-dupe reader (nu1,nu2) grid 8x8, struct classes: "
          f"{len(nod_classes)}")
    line = {}
    for nu in NUS:
        line[nu] = nod_sk_full(nu, nu)[0]
    ch = [str(NUS[i]) for i in range(1, len(NUS))
          if line[NUS[i]] != line[NUS[i-1]]]
    print(f"   dupe-line class changes at nu: {ch}")
    ev = []
    prev = None
    for i in range(9):
        x = F(-1) + F(2) * F(i, 8)
        k, _ = nod_sk_full(x, F(1) - x)   # nu1+nu2=1, crosses diag at 1/2
        if prev is not None and k != prev[0]:
            ev.append((prev[1], x))
        prev = (k, x)
    print(f"   off-diagonal line nu1+nu2=1 events: "
          f"{[(str(a), str(b)) for (a, b) in ev]}")

    # S4b: off-diagonal line nu1+nu2=1 at d1=-3: pin the apparent
    # "(0,1/4]" event by bisection; verify the parent-aware hand
    # FD derivation against the machinery.
    def nod_sk(nu1):
        _, st = key_of(net_nodupe(nu1, F(1) - nu1))
        return struct_key(st), st

    lo, hi = F(0), F(1, 4)
    klo = nod_sk(lo)[0]
    for _ in range(20):
        mid = (lo + hi) / 2
        if nod_sk(mid)[0] == klo:
            lo = mid
        else:
            hi = mid
    print(f"\nS4b off-diagonal '(0,1/4]' event bisected to: "
          f"({lo}, {hi}] -> pinches to nu1=0")
    # hand FD derivation check at nu1=1/4 (parent-aware + MASKING-
    # aware; both nu>0, unit 1 dead at d1=-3; non-strict constraints
    # on both sides => zero forms pass BOTH branches):
    #   parent (0,0): x2<=0; masked z1 = 1*s1*u1 - nu1*s2*u2 = 0
    #     (BOTH contributions masked off) => z1=z2=z3 are ZERO FORMS
    #     => all 8 t-combos full-dim, terminal 0 (one merged state)
    #   parent (0,1): x2>=0; z1=-nu1*x2<=0, z2=-nu2*x2<=0, z3=x2>=0
    #     => t1=t2=0 forced (dim 1 otherwise), t3=1 => (0,0,1) only,
    #     terminal x2
    #   => FD terminal set {0, x2} is CONSTANT along the line; the
    #     only walls are the two zero-form blooms (nu1=0, nu2=0).
    _, st = nod_sk(F(1, 4))
    fd = sorted(st["fd"])
    hand = sorted([((0, 0), tuple(t)) for t in product((0, 1), repeat=3)]
                  + [((0, 1), (0, 0, 1))])
    p00_terms = {st["terms"][p] for p in fd if p[0] == (0, 0)}
    p01_terms = {st["terms"][p] for p in fd if p[0] == (0, 1)}
    ok = (fd == hand and len(p00_terms) == 1
          and p00_terms.isdisjoint(p01_terms))
    print(f"S4b machinery FD set at nu1=1/4: {fd}")
    print(f"S4b hand prediction: {hand}")
    print(f"S4b terminals: p(0,0) share ONE merged state: "
          f"{len(p00_terms) == 1}; disjoint from p(0,1): "
          f"{p00_terms.isdisjoint(p01_terms)} "
          f"-> {'MATCH' if ok else 'MISMATCH — investigate'}")

    # S3b: the law candidates
    def boxmax(coeffs, d):
        """max over box [-2,2]^2 of |a.x + d| (d=0 for unit forms)."""
        a1, a2 = coeffs
        return abs(d) + 2 * abs(a1) + 2 * abs(a2)
    print("\nS3b law candidates:")
    print("   max_B|r1.x+d1| for r1=(1,1), d1=0:", boxmax((1, 1), 0))
    for nu in (F(-1), F(0), F(1, 2), F(1), F(3, 2), F(2)):
        m1 = (1 - nu, 1 + nu)  # m1 = (1-nu)x1 + (1+nu)x2 + d1
        print(f"   nu={nu}: max_B|m1| = {boxmax(m1, 0)}; "
              f"max_B|m1 - d1|... wall cand d1=+/-{boxmax(m1, 0)}")


if __name__ == "__main__":
    main()
