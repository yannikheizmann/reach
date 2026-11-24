#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m009_unitC_run.py — THE REGISTERED ENGINE for M009 UNIT C:
THE LEVEL-2 LIFT (queue item 2 — the second-level
reader-bias wall inventory). Registered 2026-11-19 against
the frozen design draft math/notes/M009-unitC-design-draft.md
(the draft, the spot-check history, the (λ55) adjudication:
E1/E2/E4 accepted, E3 half-refuted, L2-F promoted; every
frozen table machine-confirmed by BOTH engines before this
registration). The exp-022 probe.py machinery is reused
READ-ONLY (the registered instrument: L.structure /
P.struct_key / the depth-20 exact bisection). All arithmetic
exact (Fractions); CPU only; no randomness. FAILs preserved
verbatim.

THE QUESTION (M009 §7(2)): every registered exp-022 family
freezes the LEVEL-2 READER BIASES at zero. Does the level-1
wall dictionary LIFT through the composition to the
second-level reader's OWN bias parameter?

THE FAMILIES (skeleton [2,2,3,1]; box [−2,2]²; the reader
rows (1,−ν₁),(1,−ν₂),(0,1); the out row (1,−1,1) bias 0;
the sweep parameter D = the reader bias; the sweep line =
the 33 samples {−6 + 12·i/32}):
  L2-A: r1=(1,1), r2=(1,−1), d1=d2=0; ν1=ν2=1; sweep D =
    the FIRST reader bias.
  L2-B: r1=(1,0), r2=(0,1), d1=−3, d2=0; ν1=1, ν2=2;
    sweep D = the first reader bias.
  L2-C: L2-B with ν1=1/2.
  L2-D: the L2-A skeleton; sweep D = the THIRD reader bias.
  L2-E: the L2-A skeleton with ν1=ν2=3/2.
  L2-F: the L2-A skeleton with ν1=ν2=1/2 (the no-aliasing
    regime — promoted at the (λ55) adjudication).

THE FROZEN LAWS (the draft §3, adjudicated):
  LC-1′ the reader-bias walls are the composed forms'
    extremum degeneracies over the OTHER-CONSTRAINT-
    RESTRICTED SLICES (the parent cell ∩ the other
    readers' active bit regions); the STRENGTH lift: the
    −4 walls; the CORNER lift with the REGIME DIVERGENCE:
    the level-2 corner wall sits at 4|ν| for every tested
    ν ∈ {1/2, 1, 3/2} — NO |ν|<1 aliasing (the level-1
    closed form 2(|1−ν|+|1+ν|) plateaus at 4 because the
    box corners (±2,∓2) attain it; the parent cell (1,1)
    excludes them).
  LC-2 the carrier-position law: the L2-B/C wall at 2ν₁.
  LC-3 the L2-D −2 wall is a COMPOUND event: the FD joint
    ((1,1),(1,1,1)) BORN (the slice extremum: max(x1−x2)
    over {x2≥0} = 2 at (2,0)) while the non-FD dupe joints
    ((1,1),(1,0,1)), ((1,1),(0,1,1)) DIE.
  LC-4 the zero-form bloom (the dropped-unit constant
    forms) coincides with the branch deaths at 0 — the
    DOUBLE events.
  LC-5 every distinct wall an ON-WALL SPIKE.
  LC-6 no NEW dictionary type at these loci (the honest
    locus-bounded negative).

THE FROZEN TABLES (bracket midpoints; a position listed
twice = a double event):
  L2-A (−4, 0, 0, 4); L2-B (0, 0, 2); L2-C (0, 0, 1);
  L2-D (−4, −2, 0, 0); L2-E (−4, 0, 0, 6);
  L2-F (−4, 0, 0, 2).

THE COUNT CONTRACT (frozen: 72):
  P-C1 the six bracket tables (positions AND
    multiplicities): 6.
  P-C2 the SPIKE classification at the 16 distinct
    positions (A 3, B 2, C 2, D 3, E 3, F 3): 16.
  P-C3 the closed-form position laws: 6.
  P-C4 the composed-form per-cell ranges at D* = −1:
    40 exact (min,max) values (A 8, B 4, C 4, D 8, E 8,
    F 8).
  P-C5 the anatomy anchors: 4 (the −2-wall joint-dims
    triple (None, 0, 1); the FD diff across −2 =
    {((1,1),(1,1,1))}; the L2-A −4-wall FD diff = the
    exact 3-joint set; the dims1 stability along all six
    lines).
The engine recomputes the count statically BEFORE the run
and asserts 72 after.
"""

import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.join(HERE, "..", "experiments", "exp-022-general-unit-walls")
EXP = os.path.abspath(EXP)
sys.path.insert(0, EXP)

spec = importlib.util.spec_from_file_location("probe", os.path.join(EXP, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe"] = P
spec.loader.exec_module(P)

L, rp = P.L, P.rp

OUT = []


def say(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line, flush=True)


NCHECK = 0
NFAIL = 0


def check(name, ok, detail=""):
    global NCHECK, NFAIL
    NCHECK += 1
    if not ok:
        NFAIL += 1
    say(("PASS" if ok else "FAIL"), "|", name, ("| " + str(detail)) if detail else "")


# ---------------------------------------------------------- the families --

BOX = (F(-2), F(2))


def net_of(fam, D):
    """The registered skeleton with the family's reader-bias
    parameter: fam['which'] = the swept reader row's index."""
    b = [F(0), F(0), F(0)]
    b[fam["which"]] = D
    return rp.Net([2, 2, 3, 1], [
        ([[F(x) for x in fam["r1"]], [F(x) for x in fam["r2"]]],
         [F(fam["d1"]), F(fam["d2"])]),
        ([[F(1), F(-fam["nu1"])], [F(1), F(-fam["nu2"])], [F(0), F(1)]],
         b),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def skof(net):
    st = L.structure(net)
    return P.struct_key(st), st


# ------------------------------------------------------ wall machinery --
# (the registered instrument pattern: the exp-022
# walls_on_line depth-20 exact bisection)

def walls_on_line(samples, net_at, depth=20):
    keys = [net_at(x) for x in samples]
    brackets = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        klo, khi = keys[i - 1], keys[i]
        if klo == khi:
            continue
        for _ in range(depth):
            mid = (lo + hi) / 2
            km = net_at(mid)
            if km == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    return brackets


# ------------------------------------------- exact composed-form extrema --

def cell_constraints(fam, s):
    """The parent cell as a list of (a1, a2, c): a1*x1 + a2*x2 <= c
    (the box + the s-sign constraints on the level-1 units)."""
    r1, r2, d1, d2 = fam["r1"], fam["r2"], fam["d1"], fam["d2"]
    cons = [(F(1), F(0), BOX[1]), (F(-1), F(0), -BOX[0]),
            (F(0), F(1), BOX[1]), (F(0), F(-1), -BOX[0])]
    for j, (r, d) in enumerate(((r1, d1), (r2, d2))):
        if s[j] == 1:
            # [DATED FIX 2026-11-19 — run-1 Bug B: the bias sign
            # was SWAPPED here (−d), invisible at d=0, wrong for
            # the dead-unit skeleton; the r.x + d >= 0 side is
            # −r.x <= +d:]
            cons.append((F(-r[0]), F(-r[1]), F(d)))
        else:
            # [DATED FIX 2026-11-19 — run-1 Bug B: the r.x + d <= 0
            # side is r.x <= −d, not r.x <= +d:]
            cons.append((F(r[0]), F(r[1]), F(-d)))
    return cons


def cell_vertices(cons):
    """Exact 2-d vertex enumeration: all feasible constraint-pair
    intersections, deduped. Empty list = the empty cell."""
    verts = set()
    n = len(cons)
    for i in range(n):
        a1, b1, c1 = cons[i]
        for j in range(i + 1, n):
            a2, b2, c2 = cons[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            x1 = (c1 * b2 - c2 * b1) / det
            x2 = (a1 * c2 - a2 * c1) / det
            if all(a * x1 + b * x2 <= c for (a, b, c) in cons):
                verts.add((x1, x2))
    return sorted(verts)


def composed_form(fam, row, s, D):
    """The swept reader row's composed masked form on the parent
    cell s: the affine coefficients (p1, p2, q) with value
    p1*x1 + p2*x2 + q. row = (w1, w2); the s_j=0 units DROPPED."""
    p1 = p2 = F(0)
    q = D
    for j, (r, d) in enumerate(((fam["r1"], fam["d1"]),
                                (fam["r2"], fam["d2"]))):
        if s[j] == 1:
            p1 += row[j] * F(r[0])
            p2 += row[j] * F(r[1])
            q += row[j] * F(d)
    return (p1, p2, q)


def cell_range(fam, row, s, D):
    """The composed form's exact (min, max) over the parent cell
    (None if the cell is empty)."""
    verts = cell_vertices(cell_constraints(fam, s))
    if not verts:
        return None
    p1, p2, q = composed_form(fam, row, s, D)
    vals = [p1 * x1 + p2 * x2 + q for (x1, x2) in verts]
    return (min(vals), max(vals))


# ------------------------------------------------------------- families --

ONE, HALF, THREEHALF = F(1), F(1, 2), F(3, 2)

# The reader row of the swept unit: reader1 (1,-nu) for all
# families except L2-D (reader3 = (0,1)).

FAMILIES = [
    dict(name="L2-A", r1=(1, 1), r2=(1, -1), d1=0, d2=0,
         nu1=ONE, nu2=ONE, which=0,
         row=(ONE, -ONE),
         cells=[(1, 1), (1, 0), (0, 1), (0, 0)],
         midpoints=[F(-4), F(0), F(0), F(4)],
         positions=[F(-4), F(0), F(4)],
         formulas=[F(-4), F(0), 4 * ONE],          # LC-1' strength/bloom/corner(4ν)
         ranges={(1, 1): (F(-5), F(3)), (1, 0): (F(-1), F(3)),
                 (0, 1): (F(-5), F(-1)), (0, 0): (F(-1), F(-1))}),
    dict(name="L2-B", r1=(1, 0), r2=(0, 1), d1=-3, d2=0,
         nu1=ONE, nu2=F(2), which=0,
         row=(ONE, -ONE),
         cells=[(0, 1), (0, 0)],
         midpoints=[F(0), F(0), F(2)],
         positions=[F(0), F(2)],
         formulas=[F(0), 2 * ONE],                  # LC-2 carrier(2ν1)
         ranges={(0, 1): (F(-3), F(-1)), (0, 0): (F(-1), F(-1))}),
    dict(name="L2-C", r1=(1, 0), r2=(0, 1), d1=-3, d2=0,
         nu1=HALF, nu2=F(2), which=0,
         row=(ONE, -HALF),
         cells=[(0, 1), (0, 0)],
         midpoints=[F(0), F(0), F(1)],
         positions=[F(0), F(1)],
         formulas=[F(0), 2 * HALF],                # LC-2 carrier(2ν1)
         ranges={(0, 1): (F(-2), F(-1)), (0, 0): (F(-1), F(-1))}),
    dict(name="L2-D", r1=(1, 1), r2=(1, -1), d1=0, d2=0,
         nu1=ONE, nu2=ONE, which=2,
         row=(F(0), F(1)),
         cells=[(1, 1), (1, 0), (0, 1), (0, 0)],
         midpoints=[F(-4), F(-2), F(0), F(0)],
         positions=[F(-4), F(-2), F(0)],
         formulas=[F(-4), F(-2), F(0)],             # LC-3 strength/compound/bloom
         ranges={(1, 1): (F(-1), F(3)), (1, 0): (F(-1), F(-1)),
                 (0, 1): (F(-1), F(3)), (0, 0): (F(-1), F(-1))}),
    dict(name="L2-E", r1=(1, 1), r2=(1, -1), d1=0, d2=0,
         nu1=THREEHALF, nu2=THREEHALF, which=0,
         row=(ONE, -THREEHALF),
         cells=[(1, 1), (1, 0), (0, 1), (0, 0)],
         midpoints=[F(-4), F(0), F(0), F(6)],
         positions=[F(-4), F(0), F(6)],
         formulas=[F(-4), F(0), 4 * THREEHALF],    # LC-1' corner(4ν)
         ranges={(1, 1): (F(-7), F(3)), (1, 0): (F(-1), F(3)),
                 (0, 1): (F(-7), F(-1)), (0, 0): (F(-1), F(-1))}),
    dict(name="L2-F", r1=(1, 1), r2=(1, -1), d1=0, d2=0,
         nu1=HALF, nu2=HALF, which=0,
         row=(ONE, -HALF),
         cells=[(1, 1), (1, 0), (0, 1), (0, 0)],
         midpoints=[F(-4), F(0), F(0), F(2)],
         positions=[F(-4), F(0), F(2)],
         formulas=[F(-4), F(0), 4 * HALF],         # LC-1' corner(4ν) — the no-aliasing face
         ranges={(1, 1): (F(-3), F(3)), (1, 0): (F(-1), F(3)),
                 (0, 1): (F(-3), F(-1)), (0, 0): (F(-1), F(-1))}),
]

DSTAR = F(-1)
EPS = F(1, 64)
SAMPLES = [F(-6) + F(12) * F(i, 32) for i in range(33)]


def static_count():
    """THE STATIC COUNT AUDIT: recompute the frozen contract 72
    from the declared structures BEFORE the run."""
    n = 0
    for fam in FAMILIES:
        n += 1                                  # P-C1
        n += len(fam["positions"])              # P-C2
        n += 1                                  # P-C3
        n += 2 * len(fam["cells"])              # P-C4
    n += 4                                      # P-C5
    return n


def main():
    t0 = time.time()
    say("M009 UNIT C — THE LEVEL-2 LIFT (the registered run)")
    say("static count audit:", static_count(), "(frozen: 72)")
    assert static_count() == 72, "THE STATIC COUNT CONTRACT FAILED"

    for fam in FAMILIES:
        name = fam["name"]
        say("--", name)

        def key_at(D, fam=fam):
            return skof(net_of(fam, D))[0]

        # P-C1: the bracket table (positions AND multiplicities)
        brs = walls_on_line(SAMPLES, key_at)
        ok = len(brs) == len(fam["midpoints"])
        if ok:
            for br, w in zip(brs, fam["midpoints"]):
                if abs(((br[0] + br[1]) / 2) - w) > F(1, 1000):
                    ok = False
        check("P-C1 %s bracket table %s" % (name, fam["midpoints"]),
              ok, [tuple(str(x) for x in br) for br in brs])

        # P-C2: the SPIKE classification at each distinct position
        for w in fam["positions"]:
            kl = key_at(w - EPS)
            kw = key_at(w)
            kr = key_at(w + EPS)
            cls = ("SPIKE" if kw not in (kl, kr)
                   else ("THROUGH" if kl != kr else "SHADOWED-POINT"))
            check("P-C2 %s wall %s is SPIKE" % (name, str(w)),
                  cls == "SPIKE", cls)

        # P-C3: the closed-form position laws — the formula
        # values (the corner COMPUTED from the family's ν)
        # must match the measured walls, bijectively within
        # the bisection tolerance.
        # [DATED FIX 2026-11-19 — run-1 Bug C: this check
        # compared the bisection midpoints with EXACT equality
        # — the midpoints are wall ± 3/2^24 by construction
        # and never exactly the wall; the tolerance comparison
        # (P-C1's pattern) is the correct instrument.]
        mids = [(br[0] + br[1]) / 2 for br in brs]
        fvals = list(fam["formulas"])
        # every formula value matched by a bracket:
        ok = all(any(abs(m - v) <= F(1, 1000) for m in mids)
                 for v in fvals)
        # every bracket matched by a formula value:
        ok = ok and all(any(abs(m - v) <= F(1, 1000) for v in fvals)
                        for m in mids)
        check("P-C3 %s closed-form positions %s"
              % (name, [str(p) for p in fvals]), ok,
              [str(x) for x in mids])

        # P-C4: the composed-form per-cell ranges at D* = -1 —
        # the min and the max are SEPARATE faces (the frozen
        # contract counts values, not pairs).
        # [DATED FIX 2026-11-19 — run-1 Bug A: one combined
        # check per cell gave 20 runtime checks where the
        # contract's semantic is 40 individual value faces;
        # the run-time count assertion caught the 52 != 72.]
        for s in fam["cells"]:
            rng = cell_range(fam, fam["row"], s, DSTAR)
            exp = fam["ranges"][s]
            check("P-C4 %s cell %s range min %s"
                  % (name, s, exp[0]),
                  rng is not None and rng[0] == exp[0],
                  str(rng) if (rng is None or rng[0] != exp[0]) else "")
            check("P-C4 %s cell %s range max %s"
                  % (name, s, exp[1]),
                  rng is not None and rng[1] == exp[1],
                  str(rng) if (rng is None or rng[1] != exp[1]) else "")

    # ------------------------------- P-C5: the anatomy anchors --
    say("-- P-C5 the anatomy anchors")

    famD = FAMILIES[3]   # L2-D
    famA = FAMILIES[0]   # L2-A

    # (1) the -2-wall joint-dims triple ((1,1),(1,0,1)):
    #     (None, 0, 1)
    triple = []
    for D in (F(-2) - EPS, F(-2), F(-2) + EPS):
        _, st = skof(net_of(famD, D))
        triple.append(st["paths"].get(((1, 1), (1, 0, 1))))
    check("P-C5 the -2-wall joint-dims triple (None, 0, 1)",
          triple == [None, 0, 1], triple)

    # (2) the FD diff across -2 (L2-D): {((1,1),(1,1,1))} born
    fd_m1 = skof(net_of(famD, F(-1)))[1]["fd"]
    fd_m3 = skof(net_of(famD, F(-3)))[1]["fd"]
    check("P-C5 the FD diff across -2 = {((1,1),(1,1,1))}",
          fd_m1 - fd_m3 == {((1, 1), (1, 1, 1))},
          sorted(fd_m1 - fd_m3))

    # (3) the L2-A -4-wall FD diff: the exact 3-joint set
    fdA_m3 = skof(net_of(famA, F(-3)))[1]["fd"]
    fdA_m5 = skof(net_of(famA, F(-5)))[1]["fd"]
    exp3 = {((1, 1), (1, 1, 1)), ((1, 0), (1, 1, 0)),
            ((1, 0), (1, 1, 1))}
    check("P-C5 the L2-A -4-wall FD diff (the 3-joint set)",
          fdA_m3 - fdA_m5 == exp3, sorted(fdA_m3 - fdA_m5))

    # (4) the dims1 stability along ALL SIX lines
    ok = True
    for fam in FAMILIES:
        generic = fam["name"] in ("L2-A", "L2-D", "L2-E", "L2-F")
        for D in SAMPLES:
            dims1 = skof(net_of(fam, D))[1]["dims1"]
            if generic:
                if not all(dims1[s] == 2
                           for s in [(0, 0), (0, 1), (1, 0), (1, 1)]):
                    ok = False
            else:
                if not (dims1[(0, 0)] == 2 and dims1[(0, 1)] == 2
                        and dims1[(1, 0)] is None
                        and dims1[(1, 1)] is None):
                    ok = False
    check("P-C5 the dims1 stability along all six lines", ok)

    # --------------------------------------------------- the tally --
    say("== TOTAL CHECKS:", NCHECK, "(frozen contract: 72)")
    say("== FAILURES:", NFAIL)
    assert NCHECK == 72, "THE RUN-TIME COUNT CONTRACT FAILED"
    res = {"unit": "M009-unitC-level2-lift",
           "checks": NCHECK, "failures": NFAIL,
           "elapsed_s": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "m009_unitC_results.json"), "w") as f:
        json.dump(res, f, indent=1)
    say("RESULT:", "ALL PASS" if NFAIL == 0 else "FAILURES PRESENT")
    return 0 if NFAIL == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
