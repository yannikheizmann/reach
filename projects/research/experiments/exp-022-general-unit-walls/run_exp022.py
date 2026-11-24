#!/usr/bin/env python3
"""exp-022 REGISTERED RUN (v1 FROZEN + pre-run amendment + v2
registration; see README.md). run-1 (preserved: results/
exp022-run1.txt) executed the v1 checks with a harness defect
(line-scan helpers returned the DRIFTING table_key instead of the
registered struct_key) and cleanly refuted the v1 P-5 p(1,1)
anatomy. THIS script is run-3 [2026-11-18 dated docstring fix
(E24 nit): said "run-2", stale prose from the edit-in-place
evolution; the file is the run-3 version (v3 checks, run-3
outputs); code unchanged]: the registered instrument
(struct_key) everywhere + the v3 checks.

Checks:
  v1 re-tested under the registered instrument:
    U1 wall sets per nu + class count 14; U5 nu-line walls {0};
    U2 rotation walls {1/2}; U3 class count 12; U3 dupe-line {0};
    U3 off-diagonal {0,1,2}; P-4 anatomy (regression);
    U4 sweeps measured once, compared to the v1 sets (recorded as
    cleanly refuted where they differ) AND the v2 sets.
  v2 checks:
    p(1,1) quadrant-law anatomy at 4 NEW points (full FD sets +
    group-size profiles + permanent merges);
    v2 sweep wall sets {−1,0,1/2} (nu1=1/2) and
    {−3/2,−1/2,0} (nu1=−1/2);
    U4 grid class count (measured).

Exact Fractions; bisection depth 20; CPU-only; no randomness.
"""
import importlib.util
import json
import os
import sys
import time
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

spec = importlib.util.spec_from_file_location("probe", os.path.join(HERE, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe"] = P
spec.loader.exec_module(P)

L, rp = P.L, P.rp

OUT = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line, flush=True)
    OUT.append(line)


VERDICTS = []


def check(name, ok, detail=""):
    VERDICTS.append((name, bool(ok), detail))
    say(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))


def record(name, detail):
    say(f"[RECORDED] {name} — {detail}")


# ---------------------------------------------------------------- nets --

def net_gen_units(r1, r2, d1, d2, nu):
    return rp.Net([2, 2, 3, 1], [
        ([[F(r1[0]), F(r1[1])], [F(r2[0]), F(r2[1])]], [F(d1), F(d2)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_nodupe(nu1, nu2, d1):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def skof(net):
    """THE REGISTERED INSTRUMENT: drift-free structural key."""
    st = L.structure(net)
    return P.struct_key(st), st


# ------------------------------------------------------- wall machinery --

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


def bracket_matches(br, p):
    lo, hi = br
    return lo <= p <= hi


def wall_set_check(name, brackets, predicted):
    unmatched_br = [b for b in brackets
                    if not any(bracket_matches(b, p) for p in predicted)]
    matched_p = [p for p in predicted
                 if any(bracket_matches(b, p) for b in brackets)]
    missing_p = [p for p in predicted if p not in matched_p]
    ok = not unmatched_br and not missing_p
    detail = (f"measured brackets {[(str(a), str(b)) for (a, b) in brackets]}; "
              f"predicted {sorted(set(predicted))}; "
              f"unmatched brackets {[(str(a), str(b)) for (a, b) in unmatched_br]}; "
              f"unmatched predictions {[str(p) for p in missing_p]}")
    check(name, ok, detail)
    return ok


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


# ======================================================================== ==

def main():
    t0 = time.time()
    DS = [F(x) for x in ("-7", "-5", "-4", "-3", "-2", "-3/2", "-1",
                         "-1/2", "0", "1/2", "1", "3/2", "2", "3",
                         "4", "5", "7")]
    NUS = [F(x) for x in ("-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2")]

    # ------------------------------------------------- v1: U1 (regression)
    say("== v1/U1: (d1,nu) grid, generic units (registered instrument)")
    grid_classes = defaultdict(int)
    for d1 in DS:
        for nu in NUS:
            k, _ = skof(net_gen_units((1, 1), (1, -1), d1, 0, nu))
            grid_classes[k] += 1
    check("v1/P-3 U1 class count = 14", len(grid_classes) == 14,
          f"measured {len(grid_classes)} classes over {len(DS)*len(NUS)} points")

    for nu in NUS:
        pred = {F(-4), F(4)}
        if nu == F(3, 2):
            pred.add(F(6))

        def net_at(x, nu=nu):
            return skof(net_gen_units((1, 1), (1, -1), x, 0, nu))[0]

        brackets = walls_on_line(DS, net_at)
        wall_set_check(f"v1/P-1 U1 wall set at nu={nu}", brackets, pred)
        if nu == F(3, 2):
            k6 = skof(net_gen_units((1, 1), (1, -1), -6, 0, nu))[0]
            k5 = skof(net_gen_units((1, 1), (1, -1), -5, 0, nu))[0]
            check("v1/P-1 U1 shadowing: class(-6) == class(-5) at nu=3/2",
                  k6 == k5, f"{'same' if k6 == k5 else 'DIFFERENT'}")

    # ------------------------------------------------- v1: U5 (regression)
    say("== v1/U5: nu-lines at internal d1 in {-3,-1,1,3}")
    NU_LINE = fine(F(-2), F(2), 32)
    for d1 in (F(-3), F(-1), F(1), F(3)):
        def net_at(x, d1=d1):
            return skof(net_gen_units((1, 1), (1, -1), d1, 0, x))[0]
        wall_set_check(f"v1/P-1 U5 wall set on nu-line at d1={d1}",
                       walls_on_line(NU_LINE, net_at), {F(0)})

    # ------------------------------------------------- v1: U2 (was confounded)
    say("== v1/U2: rotation r2=(1,-1+t), d1=-3, nu=1 (clean instrument)")
    T_LINE = fine(F(0), F(3), 24)

    def net_at_t(x):
        return skof(net_gen_units((1, 1), (1, -1 + x), -3, 0, 1))[0]

    wall_set_check("v1/P-2 U2 rotation wall set",
                   walls_on_line(T_LINE, net_at_t), {F(1, 2)})

    # ------------------------------------------------- v1: U3 (was confounded)
    say("== v1/U3: no-dupe dead-unit grid + lines (clean instrument)")
    nod_classes = defaultdict(int)
    for nu1 in NUS:
        for nu2 in NUS:
            k, _ = skof(net_nodupe(nu1, nu2, -3))
            nod_classes[k] += 1
    check("v1/P-3 U3 class count = 12", len(nod_classes) == 12,
          f"measured {len(nod_classes)} classes over 64 points")

    DUPE_LINE = fine(F(-2), F(2), 32)

    def net_at_dupe(nu):
        return skof(net_nodupe(nu, nu, -3))[0]

    wall_set_check("v1/P-3 U3 dupe-line walls (amended: exactly {0})",
                   walls_on_line(DUPE_LINE, net_at_dupe), {F(0)})

    OFF_LINE = fine(F(-1), F(2), 24)   # nu2 = 1 - nu1

    def net_at_off(x):
        return skof(net_nodupe(x, 1 - x, -3))[0]

    wall_set_check("v1/P-3 U3 off-diagonal walls",
                   walls_on_line(OFF_LINE, net_at_off),
                   {F(0), F(1), F(2)})

    # ------------------------------------------------- v1: P-4 (regression)
    say("== v1/P-4: U3 anatomy at (nu1,nu2)=(1/4,3/4)")
    _, st = skof(net_nodupe(F(1, 4), F(3, 4), -3))
    fd = sorted(st["fd"])
    hand = sorted([((0, 0), tuple(t)) for t in product((0, 1), repeat=3)]
                  + [((0, 1), (0, 0, 1))])
    check("v1/P-4 U3 FD set (9 paths)", fd == hand,
          "9/9 as predicted" if fd == hand else f"machinery {fd}")
    p00_terms = {st["terms"][p] for p in fd if p[0] == (0, 0)}
    p01_terms = {st["terms"][p] for p in fd if p[0] == (0, 1)}
    check("v1/P-4 U3 p(0,0) ONE terminal, disjoint from p(0,1)",
          len(p00_terms) == 1 and p00_terms.isdisjoint(p01_terms),
          f"|p00 terms|={len(p00_terms)}, "
          f"disjoint={p00_terms.isdisjoint(p01_terms)}")

    # ============================================== v2: U4 both-alive ====
    say("== v2: U4 (d1=0) quadrant-law anatomy at NEW points")

    def v2_anatomy(name, nu1, nu2, p01_bits, p11_live, merge_with_p11,
                   sizes):
        """merge_with_p11: None (p01 singleton) or the p11 t-triple
        whose terminal must merge with p01's. sizes: expected
        multiset of group sizes (sorted)."""
        _, st = skof(net_nodupe(nu1, nu2, 0))
        fd = sorted(st["fd"])
        p00 = sorted([((0, 0), tuple(t)) for t in product((0, 1), repeat=3)])
        p10 = sorted([((1, 0), (1, 1, 0)), ((1, 0), (1, 1, 1))])
        p01 = [((0, 1), tuple(p01_bits))]
        p11 = [((1, 1), tuple(t)) for t in p11_live]
        pred_fd = sorted(p00 + p10 + p01 + p11)
        ok_fd = fd == pred_fd
        check(f"v2-5 anatomy FD set at ({nu1},{nu2})", ok_fd,
              "" if ok_fd else f"machinery={fd}; predicted={pred_fd}")
        groups = defaultdict(list)
        for p in fd:
            groups[st["terms"][p]].append(p)
        gsets = {frozenset(v) for v in groups.values()}
        got_sizes = sorted(len(g) for g in gsets)
        check(f"v2-5 group-size profile at ({nu1},{nu2})",
              got_sizes == sorted(sizes),
              f"machinery {got_sizes}, predicted {sorted(sizes)}")
        t0_group = frozenset(tuple(p) for p in p00 + p10)
        check(f"v2-2 zero-terminal group (10 paths) at ({nu1},{nu2})",
              t0_group in gsets,
              f"sizes {got_sizes}")
        if merge_with_p11 is None:
            g01 = frozenset(tuple(x) for x in p01)
            check(f"v2-3 p01 terminal singleton at ({nu1},{nu2})",
                  g01 in gsets, f"sizes {got_sizes}")
        else:
            gpair = frozenset(tuple(x) for x in
                              p01 + [((1, 1), tuple(merge_with_p11))])
            check(f"v2-3 p01 merge with p11{merge_with_p11} at ({nu1},{nu2})",
                  gpair in gsets, f"sizes {got_sizes}")

    # (+,+) (1/4, 3/2): nu1<nu2 -> p11 {(1,1,1),(1,0,1),(0,0,1)};
    # p01 (0,0,1) merges with p11(0,0,1) [x2]; sizes [2,10,1,1]
    v2_anatomy("A2", F(1, 4), F(3, 2), (0, 0, 1),
               [(1, 1, 1), (1, 0, 1), (0, 0, 1)],
               merge_with_p11=(0, 0, 1), sizes=[2, 10, 1, 1])
    # (-,+) (-3/2, 1/2): p11 {(1,1,1),(1,0,1)}; p01 (1,0,1) singleton;
    # sizes [1,1,1,10]
    v2_anatomy("B2", F(-3, 2), F(1, 2), (1, 0, 1),
               [(1, 1, 1), (1, 0, 1)],
               merge_with_p11=None, sizes=[1, 1, 1, 10])
    # (+,-) (3/2, -1/2): p11 {(1,1,1),(0,1,1)}; p01 (0,1,1) singleton;
    # sizes [1,1,1,10]
    v2_anatomy("C2", F(3, 2), F(-1, 2), (0, 1, 1),
               [(1, 1, 1), (0, 1, 1)],
               merge_with_p11=None, sizes=[1, 1, 1, 10])
    # (-,-) (-1/2, -2): p11 {(1,1,1)}; p01 (1,1,1) merges with it;
    # sizes [2,10]
    v2_anatomy("D2", F(-1, 2), F(-2), (1, 1, 1),
               [(1, 1, 1)],
               merge_with_p11=(1, 1, 1), sizes=[2, 10])

    # ------------------------------------------------ sweeps (v2 refuted; v3)
    say("== sweeps: v2 sets RECORDED (refuted in run-2); v3 law on NEW sweeps")
    SWEEP = fine(F(-2), F(2), 32)

    def net_at_s1(x):
        return skof(net_nodupe(F(1, 2), x, 0))[0]

    br1 = walls_on_line(SWEEP, net_at_s1)
    walls1 = sorted(set(p for p in (F(-2), F(-3, 2), F(-1), F(-1, 2),
                                    F(0), F(1, 2), F(1), F(3, 2), F(2))
                        if any(bracket_matches(b, p) for b in br1)))
    record("v2 sweep nu1=1/2 (refuted run-2)",
           f"measured walls {[str(w) for w in walls1]}; "
           f"v2 predicted {{-1,0,1/2}}: the unpredicted wall is "
           f"nu2=nu1-1 (v3-1 global law)")

    def net_at_s2(x):
        return skof(net_nodupe(F(-1, 2), x, 0))[0]

    br2 = walls_on_line(SWEEP, net_at_s2)
    walls2 = sorted(set(p for p in (F(-2), F(-3, 2), F(-1), F(-1, 2),
                                    F(0), F(1, 2), F(1), F(3, 2), F(2))
                        if any(bracket_matches(b, p) for b in br2)))
    record("v2 sweep nu1=-1/2 (refuted run-2)",
           f"measured walls {[str(w) for w in walls2]}; "
           f"v2 predicted {{-3/2,-1/2,0}}: the dupe at -1/2 is "
           f"NOT a wall in (-,-) (v3-1)")

    # v3-2: NEW sweeps at nu1 = 1 and nu1 = -1
    def net_at_s3(x):
        return skof(net_nodupe(F(1), x, 0))[0]

    wall_set_check("v3-2 sweep nu1=1 walls",
                   walls_on_line(SWEEP, net_at_s3),
                   {F(-1), F(0), F(1)})

    def net_at_s4(x):
        return skof(net_nodupe(F(-1), x, 0))[0]

    wall_set_check("v3-2 sweep nu1=-1 walls",
                   walls_on_line(SWEEP, net_at_s4),
                   {F(-2), F(0)})

    # ------------------------------------------------ v1: U4 grid count
    u4_classes = defaultdict(int)
    for nu1 in NUS:
        for nu2 in NUS:
            k, _ = skof(net_nodupe(nu1, nu2, 0))
            u4_classes[k] += 1
    record("U4 grid struct classes", f"{len(u4_classes)} (no prediction)")

    # ------------------------------------------------------------- done --
    say("")
    n_pass = sum(1 for _, ok, _ in VERDICTS if ok)
    n_fail = sum(1 for _, ok, _ in VERDICTS if not ok)
    say(f"VERDICT SUMMARY: {n_pass} PASS, {n_fail} FAIL "
        f"({len(VERDICTS)} checks)")
    for name, ok, detail in VERDICTS:
        if not ok:
            say(f"  FAIL DETAIL [{name}]: {detail}")
    say(f"wall-clock: {time.time() - t0:.1f}s")

    with open(os.path.join(HERE, "results", "exp022-run3.txt"), "w") as f:
        f.write("\n".join(OUT) + "\n")
    with open(os.path.join(HERE, "results", "exp022-run3-results.json"), "w") as f:
        json.dump({"checks": [{"name": n, "pass": ok, "detail": d}
                              for (n, ok, d) in VERDICTS],
                   "u4_grid_classes": len(u4_classes),
                   "u1_grid_classes": len(grid_classes),
                   "u3_grid_classes": len(nod_classes),
                   "seconds": time.time() - t0}, f, indent=1)
    say("results written: results/exp022-run3.txt, "
        "results/exp022-run3-results.json")


if __name__ == "__main__":
    main()
