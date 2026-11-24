#!/usr/bin/env python3
"""M008 instrument: run 3 — d = 5 (simplex-6 event probe).
Predictions pre-registered in M008 §7 (run-3 registration,
2026-11-18) BEFORE this run.

D5-B: [5,6,1,1]; at c = 2 the five one-positive parents
(sigma_5 = +1) pinch to isolated points, each hosting a conc
with attrs (rank 5, size 6, pair-free, nulldim 1) — the
SIMPLEX-6, the Size Lemma's bound max(4, rank+1) TIGHT at
rank 5 (sizes 6 dead through d = 4).  Registered: EXACTLY 18
size-6 concs at c = 2 in four classes (5 parent masks + 5
t=1 paths + 4 vacuous t=0 paths at s0=0 parents + 4
z-replacement t=0 paths at two-positive s0=1 parents — the
run-2 mechanism lifted one dimension); at c = 7/4 parents
dim 5, 0 size-6; at c = 9/4 parents empty, 0 size-6;
completeness 0 at all three c.

Probe gates (must pass before PHASE 1): R3-A pos_span d=5
unit tests; R3-B dim_pts d=5 unit tests; R3-C extrusion
consistency d4->d5 (run-2 D4-A net vs its d=5 extrusion:
dim5 = dim4 + 1 wherever nonempty, None <=> None) at c in
{-9/4, -1, 3/4, 2}.

Machinery: the run-1 general-d module (m008_d3_scanner.py)
imported unchanged — analyze/scan_line/dim_pts/pos_span are
dimension-general.  Exact Fractions; CPU-only; no randomness;
timings printed.  Output preserved verbatim in
m008_d5_scanner-run3.txt.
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
S = _load("m008run2", os.path.join(HERE, "m008_d4_scanner.py"))
rp = M.rp

D = 5
ONEPOS = [(1, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 1),
          (0, 0, 1, 0, 0, 1), (0, 0, 0, 1, 0, 1),
          (0, 0, 0, 0, 1, 1)]
TWOPOS_S0 = [(1, 1, 0, 0, 0, 1), (1, 0, 1, 0, 0, 1),
             (1, 0, 0, 1, 0, 1), (1, 0, 0, 0, 1, 1)]


# ------------------------------------------------------ builders --

def d5_simplex6(c):
    """D5-B. [5,6,1,1]; u0..u4 = x1..x5; u5 = sum - c;
    z = u0; out (1), 0."""
    return rp.Net([5, 6, 1, 1], [
        ([[F(1), F(0), F(0), F(0), F(0)],
          [F(0), F(1), F(0), F(0), F(0)],
          [F(0), F(0), F(1), F(0), F(0)],
          [F(0), F(0), F(0), F(1), F(0)],
          [F(0), F(0), F(0), F(0), F(1)],
          [F(1), F(1), F(1), F(1), F(1)]],
         [F(0), F(0), F(0), F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0), F(0), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def d5_extr_lp(c):
    """d = 5 extrusion of the L-P line: u0=x1, u1=x2,
    u2=x1+x2-c (x3,x4,x5-free); z=u0; out (1), 0."""
    return rp.Net([5, 3, 1, 1], [
        ([[F(1), F(0), F(0), F(0), F(0)],
          [F(0), F(1), F(0), F(0), F(0)],
          [F(1), F(1), F(0), F(0), F(0)]], [F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


# ---------------------------------------------------------- probe --

def probe_pos_span_d5():
    e = []
    for i in range(D):
        v = [F(0)] * D
        v[i] = F(1)
        e.append(tuple(v))
    neg = [tuple(-x for x in v) for v in e]
    all1 = tuple(F(1) for _ in range(D))
    negall1 = tuple(F(-1) for _ in range(D))

    def vsum(*vs):
        return tuple(sum(v[i] for v in vs) for i in range(D))

    cases = [
        ("simplex6 {-e_i}+{(1,1,1,1,1)}", neg + [all1], True),
        ("{e_i}+{-(1,1,1,1,1)}", e + [negall1], True),
        ("{-e1,-e2,-e3,-e4,-e5}", neg, False),
        ("{-e1,-e2,-e3,-e4,(1,1,1,1,1)} (simplex6 5-subset)",
         neg[:4] + [all1], False),
        ("cross {+-e1,+-e2} (FM)",
         [e[0], neg[0], e[1], neg[1]], True),
        ("{e1,e2,e3,e4,e5}", e, False),
        ("pair {e1,-e1}", [e[0], neg[0]], True),
        ("{e1..e5,-e1-e2-e3} (FM neg)",
         e + [tuple(-x for x in vsum(e[0], e[1], e[2]))],
         False),
        ("{e1..e5,-e1-e2,-e3} (FM neg)",
         e + [tuple(-x for x in vsum(e[0], e[1])), neg[2]],
         False),
        ("{e1..e5,-e1-e2,-e3-e4-e5} (FM pos)",
         e + [tuple(-x for x in vsum(e[0], e[1])),
              tuple(-x for x in vsum(e[2], e[3], e[4]))], True),
    ]
    fails = []
    for name, S_, want in cases:
        got = M.pos_span(S_)
        ok = got == want
        print(f"   R3-A {name}: {'PASS' if ok else 'FAIL'} "
              f"(got {got}, want {want})")
        if not ok:
            fails.append(f"R3-A {name}")
    return fails


def probe_dim_d5():
    z = (F(0),) * D
    box5 = []
    for i in range(D):
        a1 = [F(0)] * D
        a1[i] = F(1)
        box5.append((tuple(a1), F(2)))
        box5.append((tuple(-x for x in a1), F(2)))
    n1 = (F(-1), F(0), F(0), F(0), F(0))
    cases = [
        ("d5 box", box5, 5),
        ("d5 x1=0", box5 + [((F(1), F(0), F(0), F(0), F(0)),
                             F(0)), (n1, F(0))], 4),
        ("d5 x1=x2=0", box5 + [((F(1), F(0), F(0), F(0), F(0)),
                                F(0)), (n1, F(0)),
                               ((F(0), F(1), F(0), F(0), F(0)),
                                F(0)),
                               ((F(0), F(-1), F(0), F(0), F(0)),
                                F(0))], 3),
        ("d5 x1=x2=x3=0", box5 + [((F(1), F(0), F(0), F(0),
                                    F(0)), F(0)), (n1, F(0)),
                                  ((F(0), F(1), F(0), F(0),
                                    F(0)), F(0)),
                                  ((F(0), F(-1), F(0), F(0),
                                    F(0)), F(0)),
                                  ((F(0), F(0), F(1), F(0),
                                    F(0)), F(0)),
                                  ((F(0), F(0), F(-1), F(0),
                                    F(0)), F(0))], 2),
        ("d5 x1=..=x4=0", box5
         + [((F(1), F(0), F(0), F(0), F(0)), F(0)),
            (n1, F(0)),
            ((F(0), F(1), F(0), F(0), F(0)), F(0)),
            ((F(0), F(-1), F(0), F(0), F(0)), F(0)),
            ((F(0), F(0), F(1), F(0), F(0)), F(0)),
            ((F(0), F(0), F(-1), F(0), F(0)), F(0)),
            ((F(0), F(0), F(0), F(1), F(0)), F(0)),
            ((F(0), F(0), F(0), F(-1), F(0)), F(0))], 1),
        ("d5 point", box5
         + [((F(1), F(0), F(0), F(0), F(0)), F(0)), (n1, F(0)),
            ((F(0), F(1), F(0), F(0), F(0)), F(0)),
            ((F(0), F(-1), F(0), F(0), F(0)), F(0)),
            ((F(0), F(0), F(1), F(0), F(0)), F(0)),
            ((F(0), F(0), F(-1), F(0), F(0)), F(0)),
            ((F(0), F(0), F(0), F(1), F(0)), F(0)),
            ((F(0), F(0), F(0), F(-1), F(0)), F(0)),
            ((F(0), F(0), F(0), F(0), F(1)), F(0)),
            ((F(0), F(0), F(0), F(0), F(-1)), F(0))], 0),
        ("d5 empty", box5 + [((F(1), F(0), F(0), F(0), F(0)),
                             F(-3))], None),
        ("d5 vacuous const", box5 + [((F(0),) * D, F(5))], 5),
        ("d5 infeasible const", box5 + [((F(0),) * D, F(-5))],
         None),
        ("d5 simplex6 origin pinch",
         box5 + [(tuple(-x for x in (F(1), F(0), F(0), F(0),
                                      F(0))), F(0)),
                 (tuple(-x for x in (F(0), F(1), F(0), F(0),
                                      F(0))), F(0)),
                 (tuple(-x for x in (F(0), F(0), F(1), F(0),
                                      F(0))), F(0)),
                 (tuple(-x for x in (F(0), F(0), F(0), F(1),
                                      F(0))), F(0)),
                 (tuple(-x for x in (F(0), F(0), F(0), F(0),
                                      F(1))), F(0)),
                 ((F(1), F(1), F(1), F(1), F(1)), F(0))], 0),
    ]
    fails = []
    for name, cons, want in cases:
        got, pts = M.dim_pts(cons, D)
        ok = got == want
        print(f"   R3-B {name}: {'PASS' if ok else 'FAIL'} "
              f"(got {got}, want {want}, {len(pts)} pts)")
        if not ok:
            fails.append(f"R3-B {name}")
    return fails


def probe_extrusion():
    fails = []
    nmask = 0
    nbad = 0
    for c in (F(-9, 4), F(-1), F(3, 4), F(2)):
        n4 = S.d4_extr_lp(c)
        n5 = d5_extr_lp(c)
        l4 = M.mask_lists(n4)
        l5 = M.mask_lists(n5)
        if set(l4) != set(l5):
            fails.append("R3-C mask key mismatch")
            return fails
        for mask in l4:
            d4_, _ = M.dim_pts(M.to_cons(l4[mask]), 4)
            d5_, _ = M.dim_pts(M.to_cons(l5[mask]), 5)
            nmask += 1
            ok = ((d4_ is None and d5_ is None)
                  or (d4_ is not None and d5_ == d4_ + 1))
            if not ok:
                nbad += 1
                if nbad <= 3:
                    print(f"   R3-C MISMATCH c={c} {mask}: "
                          f"d4={d4_} d5={d5_}")
    ok = nbad == 0
    print(f"   R3-C extrusion d4->d5 dims: {nmask} masks, "
          f"{nbad} mismatches -> {'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(f"R3-C ({nbad}/{nmask} mismatches)")
    return fails


# -------------------------------------------------------- D5-B ----

def parent_ids(s):
    k = [i for i in range(5) if s[i] == 1][0]
    ids = ["bx%dn" % (k + 1), "u5"]
    ids += ["u%d" % i for i in range(5) if s[i] == 0]
    return tuple(sorted(ids))


def t0_twopos_ids(s):
    k = [i for i in range(1, 5) if s[i] == 1][0]
    ids = ["z0", "bx%dn" % (k + 1), "u5"]
    ids += ["u%d" % i for i in range(5) if s[i] == 0]
    return tuple(sorted(ids))


def expected_18():
    exp = set()
    for s in ONEPOS:
        ids = parent_ids(s)
        exp.add((("P", s), ids))
        exp.add((("T", s, (1,)), ids))
        if s[0] == 0:
            exp.add((("T", s, (0,)), ids))
    for s in TWOPOS_S0:
        exp.add((("T", s, (0,)), t0_twopos_ids(s)))
    return exp


def d5b_check():
    fails, corrections = [], []
    for c in (F(7, 4), F(2), F(9, 4)):
        t0 = time.time()
        certs, key, attrs, degmiss, st = M.analyze(d5_simplex6(c))
        s6 = sorted((crt for crt in certs if crt[0] == "conc"
                     and attrs[crt] == (5, 6, True, 1)),
                    key=str)
        dims = {s: st["dims1"][s] for s in ONEPOS}
        if degmiss:
            fails.append(f"D5-B c={c}: deg_missing {degmiss[:2]}")
        if c == F(2):
            got = {(crt[1], crt[2]) for crt in s6}
            exp = expected_18()
            np_ = len([c for c in s6 if c[1][0] == "P"])
            nt1 = len([c for c in s6 if c[1][0] == "T"
                       and c[1][2] == (1,)])
            nt0o = len([c for c in s6 if c[1][0] == "T"
                        and c[1][2] == (0,)
                        and c[1][1] in ONEPOS])
            nt0t = len([c for c in s6 if c[1][0] == "T"
                        and c[1][2] == (0,)
                        and c[1][1] in TWOPOS_S0])
            pdims_ok = all(dims[s] == 0 for s in ONEPOS)
            ok = (pdims_ok and len(s6) == 18 and np_ == 5
                  and nt1 == 5 and nt0o == 4 and nt0t == 4
                  and got == exp)
            print(f"   D5-B c=2: one-positive parent dims "
                  f"{sorted(set(str(v) for v in dims.values()))}, "
                  f"size-6 concs: {len(s6)} total "
                  f"({np_} P + {nt1} t1 + {nt0o} t0-vac + "
                  f"{nt0t} t0-zrep; expected 5+5+4+4=18) -> "
                  f"{'PASS' if ok else 'CORRECTION'} "
                  f"[{time.time()-t0:.1f}s]")
            for crt in s6[:2]:
                print(f"      e.g. {crt}")
            if not ok:
                for m in sorted(exp - got, key=str):
                    print(f"      MISSING expected {m}")
                for m in sorted(got - exp, key=str):
                    print(f"      UNEXPECTED {m}")
                corrections.append(
                    f"D5-B c=2: parent dims {dims}, "
                    f"classification {np_}+{nt1}+{nt0o}+{nt0t}"
                    f"={len(s6)} (expected 5+5+4+4=18)")
        else:
            want_dims = 5 if c < F(2) else None
            pdims_ok = all(dims[s] == want_dims for s in ONEPOS)
            ok = pdims_ok and len(s6) == 0
            print(f"   D5-B c={c}: one-positive parent dims "
                  f"{sorted(set(str(v) for v in dims.values()))}, "
                  f"size-6 concs: {len(s6)} (predicted 0) -> "
                  f"{'PASS' if ok else 'CORRECTION'} "
                  f"[{time.time()-t0:.1f}s]")
            if not ok:
                corrections.append(
                    f"D5-B c={c}: parent dims {dims}, "
                    f"size-6 count {len(s6)}")
    return fails, corrections


# ---------------------------------------------------------- main ---

def main():
    t0 = time.time()
    print("M008 run 3: d = 5 (registered; predictions in M008 §7 "
          "run-3 registration, 2026-11-18)")
    print("PHASE 0: probe")
    fails = []
    fails += probe_pos_span_d5()
    t1 = time.time()
    fails += probe_dim_d5()
    t2 = time.time()
    print(f"   [R3-A done {t1-t0:.1f}s; R3-B done {t2-t1:.1f}s]")
    fails += probe_extrusion()
    t3 = time.time()
    print(f"   [R3-C done {t3-t2:.1f}s]")
    if fails:
        print(f"\nPROBE FAIL ({len(fails)}): registered run "
              f"BLOCKED")
        for f in fails:
            print(f"   {f}")
        print("\nRESULT: PROBE FAIL")
        return 1
    print("PHASE 0: ALL PASS")
    print("\nPHASE 1: D5-B simplex-6 event probe")
    b_fails, corrections = d5b_check()
    fails += b_fails
    t4 = time.time()
    print(f"\n   [PHASE 1 done {t4-t3:.1f}s; total {t4-t0:.1f}s; "
          f"dim calls={M.COUNTER['dim']}, "
          f"pos_span calls={M.COUNTER['pos_span']}]")
    print("\n== CORRECTIONS to the M008 §7 run-3 hand "
          "registration (data, not failures):")
    for c in corrections:
        print(f"   {c}")
    if not corrections:
        print("   (none)")
    print(f"\nRESULT: {'ALL PASS' if not fails else 'FAIL: ' + str(fails)}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
