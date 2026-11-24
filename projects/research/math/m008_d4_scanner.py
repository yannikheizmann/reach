#!/usr/bin/env python3
"""M008 instrument: run 2 — d = 4 (extrusion line + simplex-5
event probe).  Predictions pre-registered in M008 §7 (run-2
registration, 2026-11-18) BEFORE this run.

D4-A (extruded L-P at d = 4): [4,3,1,1], walls exactly
{-4,-2,0,2,4} (brackets 10, extrusion argument confirmed at
d = 3 in run-1); every wall hosts a non-persisting conc with
rank 2, size 3, pair-free + term; P1 nonempty; P2 0;
completeness 0; no shadows.

D4-B (simplex-5 event probe): [4,5,1,1]; at c = 2 the four
one-positive parents (sigma_4 = +1) pinch to isolated points,
each hosting a conc with attrs (rank 4, size 5, pair-free,
nulldim 1) — the SIMPLEX-5, the Size Lemma's live prediction
at rank 4 (size-5 certificates are dead code at d = 3).  At
c = 7/4 those parents are dim 4 with NO size-5 concs; at
c = 9/4 they are empty; completeness 0 at all three c.

Probe gates (must pass before PHASE 1): R2-A pos_span d=4
unit tests; R2-B dim_pts d=4 unit tests; R2-C extrusion
consistency (run-1 D3-2 net vs its d=4 extrusion: dim4 =
dim3 + 1 wherever nonempty, None <=> None) at c in
{-9/4, -1, 3/4, 2}.

Machinery: the run-1 general-d module (m008_d3_scanner.py)
imported unchanged — analyze/scan_line/dim_pts/pos_span are
dimension-general.  Exact Fractions; CPU-only; no randomness;
timings printed.  Output preserved verbatim in
m008_d4_scanner-run2.txt.

PROBE HISTORY (honest record): the FIRST probe launch BLOCKED
the run with 2 FAILs — both were bugs in MY probe test cases
(tuple concatenation misread as vector addition in two R2-A
sum-vector cases; a sign error writing {sum(x) <= 0} as a
nonpositive row in the R2-B origin pinch), NOT machinery
bugs (the machine answered correctly for the sets actually
specified; verified by hand).  Preserved verbatim in
m008_d4_scanner-run2-probe-fail.txt.  This file carries the
corrected test cases; the registered predictions (M008 §7
run-2 registration) are unchanged.
"""

import importlib.util
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _load("m008run1", os.path.join(HERE, "m008_d3_scanner.py"))
rp = M.rp


# ------------------------------------------------------ builders --

def d4_extr_lp(c):
    """D4-A: extruded L-P. [4,3,1,1]; u0=x1, u1=x2,
    u2=x1+x2-c (x3,x4-free); z=u0; out (1), 0."""
    return rp.Net([4, 3, 1, 1], [
        ([[F(1), F(0), F(0), F(0)],
          [F(0), F(1), F(0), F(0)],
          [F(1), F(1), F(0), F(0)]], [F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def d4_simplex5(c):
    """D4-B. [4,5,1,1]; u0..u3 = x1..x4; u4 = sum - c;
    z = u0; out (1), 0."""
    return rp.Net([4, 5, 1, 1], [
        ([[F(1), F(0), F(0), F(0)],
          [F(0), F(1), F(0), F(0)],
          [F(0), F(0), F(1), F(0)],
          [F(0), F(0), F(0), F(1)],
          [F(1), F(1), F(1), F(1)]],
         [F(0), F(0), F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


# ---------------------------------------------------------- probe --

def probe_pos_span_d4():
    e = []
    for i in range(4):
        v = [F(0)] * 4
        v[i] = F(1)
        e.append(tuple(v))
    neg = [tuple(-x for x in v) for v in e]
    all1 = tuple(F(1) for _ in range(4))
    negall1 = tuple(F(-1) for _ in range(4))

    def vsum(*vs):
        return tuple(sum(v[i] for v in vs) for i in range(4))

    cases = [
        ("simplex5 {-e_i}+{(1,1,1,1)}", neg + [all1], True),
        ("{e_i}+{-(1,1,1,1)}", e + [negall1], True),
        ("{-e1,-e2,-e3,-e4}", neg, False),
        ("{-e1,-e2,-e3,(1,1,1,1)}", neg[:3] + [all1], False),
        ("cross {+-e1,+-e2} (FM)", [e[0], neg[0], e[1], neg[1]], True),
        ("{e1,e2,e3,e4}", e, False),
        ("pair {e1,-e1}", [e[0], neg[0]], True),
        ("{e1,e2,e3,e4,-e1-e2-e3} (FM neg)",
         [e[0], e[1], e[2], e[3],
          tuple(-x for x in vsum(e[0], e[1], e[2]))], False),
        ("{e1,e2,e3,e4,-e1-e2,-e3} (FM neg)",
         [e[0], e[1], e[2], e[3],
          tuple(-x for x in vsum(e[0], e[1])), neg[2]], False),
        ("{e1,e2,e3,e4,-e1-e2,-e3-e4} (FM pos)",
         [e[0], e[1], e[2], e[3],
          tuple(-x for x in vsum(e[0], e[1])),
          tuple(-x for x in vsum(e[2], e[3]))], True),
    ]
    fails = []
    for name, S, want in cases:
        got = M.pos_span(S)
        ok = got == want
        print(f"   R2-A {name}: {'PASS' if ok else 'FAIL'} "
              f"(got {got}, want {want})")
        if not ok:
            fails.append(f"R2-A {name}")
    return fails


def probe_dim_d4():
    z = (F(0), F(0), F(0), F(0))
    box4 = []
    for i in range(4):
        a1 = [F(0)] * 4
        a1[i] = F(1)
        box4.append((tuple(a1), F(2)))
        box4.append((tuple(-x for x in a1), F(2)))
    n1 = (F(-1), F(0), F(0), F(0))
    cases = [
        ("d4 box", box4, 4, 4),
        ("d4 x1=0", box4 + [((F(1), F(0), F(0), F(0)), F(0)),
                            (n1, F(0))], 4, 3),
        ("d4 x1=x2=0", box4 + [((F(1), F(0), F(0), F(0)), F(0)),
                               (n1, F(0)),
                               ((F(0), F(1), F(0), F(0)), F(0)),
                               ((F(0), F(-1), F(0), F(0)), F(0))],
         4, 2),
        ("d4 x1=x2=x3=0", box4 + [((F(1), F(0), F(0), F(0)), F(0)),
                                 (n1, F(0)),
                                 ((F(0), F(1), F(0), F(0)), F(0)),
                                 ((F(0), F(-1), F(0), F(0)), F(0)),
                                 ((F(0), F(0), F(1), F(0)), F(0)),
                                 ((F(0), F(0), F(-1), F(0)), F(0))],
         4, 1),
        ("d4 point", box4 + [((F(1), F(0), F(0), F(0)), F(0)),
                             (n1, F(0)),
                             ((F(0), F(1), F(0), F(0)), F(0)),
                             ((F(0), F(-1), F(0), F(0)), F(0)),
                             ((F(0), F(0), F(1), F(0)), F(0)),
                             ((F(0), F(0), F(-1), F(0)), F(0)),
                             ((F(0), F(0), F(0), F(1)), F(0)),
                             ((F(0), F(0), F(0), F(-1)), F(0))],
         4, 0),
        ("d4 empty", box4 + [((F(1), F(0), F(0), F(0)), F(-3))],
         4, None),
        ("d4 vacuous const", box4 + [((F(0), F(0), F(0), F(0)),
                                      F(5))], 4, 4),
        ("d4 infeasible const", box4 + [((F(0), F(0), F(0), F(0)),
                                        F(-5))], 4, None),
        ("d4 simplex5 origin pinch",
         box4 + [(tuple(-x for x in (F(1), F(0), F(0), F(0))),
                  F(0)),
                 (tuple(-x for x in (F(0), F(1), F(0), F(0))),
                  F(0)),
                 (tuple(-x for x in (F(0), F(0), F(1), F(0))),
                  F(0)),
                 (tuple(-x for x in (F(0), F(0), F(0), F(1))),
                  F(0)),
                 ((F(1), F(1), F(1), F(1)), F(0))], 4, 0),
    ]
    fails = []
    for name, cons, d, want in cases:
        got, pts = M.dim_pts(cons, d)
        ok = got == want
        print(f"   R2-B {name}: {'PASS' if ok else 'FAIL'} "
              f"(got {got}, want {want}, {len(pts)} pts)")
        if not ok:
            fails.append(f"R2-B {name}")
    return fails


def probe_extrusion():
    fails = []
    nmask = 0
    nbad = 0
    for c in (F(-9, 4), F(-1), F(3, 4), F(2)):
        n3 = M.d3_extr_lp(c)
        n4 = d4_extr_lp(c)
        l3 = M.mask_lists(n3)
        l4 = M.mask_lists(n4)
        if set(l3) != set(l4):
            fails.append("R2-C mask key mismatch")
            return fails
        for mask in l3:
            d3_, _ = M.dim_pts(M.to_cons(l3[mask]), 3)
            d4_, _ = M.dim_pts(M.to_cons(l4[mask]), 4)
            nmask += 1
            ok = ((d3_ is None and d4_ is None)
                  or (d3_ is not None and d4_ == d3_ + 1))
            if not ok:
                nbad += 1
                if nbad <= 3:
                    print(f"   R2-C MISMATCH c={c} {mask}: "
                          f"d3={d3_} d4={d4_}")
    ok = nbad == 0
    print(f"   R2-C extrusion d3->d4 dims: {nmask} masks, "
          f"{nbad} mismatches -> {'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(f"R2-C ({nbad}/{nmask} mismatches)")
    return fails


# -------------------------------------------------------- D4-B ----

def d4b_check():
    fails, corrections = [], []
    onepos = [(1, 0, 0, 0, 1), (0, 1, 0, 0, 1),
              (0, 0, 1, 0, 1), (0, 0, 0, 1, 1)]
    for c in (F(7, 4), F(2), F(9, 4)):
        t0 = time.time()
        certs, key, attrs, degmiss, st = M.analyze(d4_simplex5(c))
        s5 = sorted((crt for crt in certs if crt[0] == "conc"
                     and attrs[crt] == (4, 5, True, 1)),
                    key=str)
        dims = {s: st["dims1"][s] for s in onepos}
        if degmiss:
            fails.append(f"D4-B c={c}: deg_missing {degmiss[:2]}")
        if c == F(2):
            pdims_ok = all(dims[s] == 0 for s in onepos)
            parent_s5 = [crt for crt in s5 if crt[1][0] == "P"]
            ok = pdims_ok and len(parent_s5) >= 4
            print(f"   D4-B c=2: one-positive parent dims "
                  f"{sorted(set(str(v) for v in dims.values()))}, "
                  f"size-5 concs: {len(s5)} total "
                  f"({len(parent_s5)} at parent masks) -> "
                  f"{'PASS' if ok else 'CORRECTION'} "
                  f"[{time.time()-t0:.1f}s]")
            for crt in s5[:2]:
                print(f"      e.g. {crt}")
            if not ok:
                corrections.append(
                    f"D4-B c=2: parent dims {dims}, "
                    f"parent-mask size-5 count {len(parent_s5)}")
        else:
            if c < F(2):
                want_dims = 4
                want_empty = False
            else:
                want_dims = None
                want_empty = True
            pdims_ok = all(dims[s] == want_dims for s in onepos)
            ok = pdims_ok and len(s5) == 0 and not want_empty or \
                (pdims_ok and len(s5) == 0 and want_empty)
            ok = pdims_ok and len(s5) == 0
            print(f"   D4-B c={c}: one-positive parent dims "
                  f"{sorted(set(str(v) for v in dims.values()))}, "
                  f"size-5 concs: {len(s5)} (predicted 0) -> "
                  f"{'PASS' if ok else 'CORRECTION'} "
                  f"[{time.time()-t0:.1f}s]")
            if not ok:
                corrections.append(
                    f"D4-B c={c}: parent dims {dims}, "
                    f"size-5 count {len(s5)}")
    return fails, corrections


# ---------------------------------------------------------- main ---

def main():
    t0 = time.time()
    print("M008 run 2: d = 4 (registered; predictions in M008 §7 "
          "run-2 registration, 2026-11-18)")
    print("PHASE 0: probe")
    fails = []
    fails += probe_pos_span_d4()
    fails += probe_dim_d4()
    t1 = time.time()
    print(f"   [R2-A+R2-B done {t1-t0:.1f}s]")
    fails += probe_extrusion()
    t2 = time.time()
    print(f"   [R2-C done {t2-t1:.1f}s]")
    if fails:
        print(f"\nPROBE FAIL ({len(fails)}): registered run "
              f"BLOCKED")
        for f in fails:
            print(f"   {f}")
        print("\nRESULT: PROBE FAIL")
        return 1
    print("PHASE 0: ALL PASS")
    print("\nPHASE 1: D4-B simplex-5 event probe")
    b_fails, corrections = d4b_check()
    fails += b_fails
    print("\nPHASE 1: D4-A extruded L-P line")
    walls = [F(-4), F(-2), F(0), F(2), F(4)]
    a_fails, a_corr = M.scan_line(
        "D4-A extruded L-P [4,3,1,1]", d4_extr_lp,
        M.fine(F(-17, 4), F(17, 4), 34),
        set(walls),
        {w: {"conc", "term"} for w in walls},
        {"rank": 2, "size": 3, "pairfree": True},
        10, {})
    fails += a_fails
    corrections += a_corr
    t3 = time.time()
    print(f"\n   [PHASE 1 done {t3-t2:.1f}s; total {t3-t0:.1f}s; "
          f"dim calls={M.COUNTER['dim']}, "
          f"pos_span calls={M.COUNTER['pos_span']}]")
    print("\n== CORRECTIONS to the M008 §7 run-2 hand "
          "registration (data, not failures):")
    for c in corrections:
        print(f"   {c}")
    if not corrections:
        print("   (none)")
    print(f"\nRESULT: {'ALL PASS' if not fails else 'FAIL: ' + str(fails)}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
