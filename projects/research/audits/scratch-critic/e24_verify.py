#!/usr/bin/env python3
"""exp-022 ADVERSARIAL AUDIT (independent critic; e24).

Re-derives the v3 wall-law predictions from first principles at
NON-DESIGNED instances (parameter values outside the registered
grids) and checks them against the exact machinery. Also re-verifies
key registered numbers (reproducibility spot-checks).

Writes a log to audits/scratch-critic/e24_verify_output.txt.
"""
import importlib.util
import os
import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.normpath(os.path.join(HERE, "..", "..", "experiments",
                                    "exp-022-general-unit-walls"))

spec = importlib.util.spec_from_file_location("probe", os.path.join(EXP, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe"] = P
spec.loader.exec_module(P)
L, rp = P.L, P.rp

OUT = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line, flush=True)
    OUT.append(line)


RESULTS = []  # (name, ok)


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    say(f"[{'OK' if ok else 'BAD'}] {name}" + (f" — {detail}" if detail else ""))


# ---------------------------------------------------------------- nets --
# U1/U5/U2 skeleton: level-1 rows r1, r2 with biases d1, d2; the
# nu-family dupe reader (1,-nu),(1,-nu),(0,1); out (1,-1,1).
def net_gen_units(r1, r2, d1, d2, nu):
    return rp.Net([2, 2, 3, 1], [
        ([[F(r1[0]), F(r1[1])], [F(r2[0]), F(r2[1])]], [F(d1), F(d2)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


# U3/U4 skeleton: axis level-1 (x1+d1, x2); no-dupe reader
# (1,-nu1),(1,-nu2),(0,1); out (1,-1,1).
def net_nodupe(nu1, nu2, d1):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def skof(net):
    st = L.structure(net)
    return P.struct_key(st), st


# ------------------------------------------------- wall machinery (copy) --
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
    check(name, ok,
          f"measured brackets {[(str(a), str(b)) for (a, b) in brackets]}; "
          f"predicted {sorted(set(predicted))}; "
          f"unmatched {[(str(a), str(b)) for (a, b) in unmatched_br]}; "
          f"missing {[str(p) for p in missing_p]}")
    return ok


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


# ============================================================ smoke test ==
say("== machinery smoke tests (hand-known dims)")
EXP4 = os.path.normpath(os.path.join(EXP, "..", "exp-004-nonidentifiable-pairs"))
spec4 = importlib.util.spec_from_file_location("run_exp004",
                                               os.path.join(EXP4, "run_exp004.py"))
e4 = importlib.util.module_from_spec(spec4)
spec4.loader.exec_module(e4)
bcons = rp.box_constraints(2)
smoke = [
    ([((F(1), F(0)), F(0)), ((F(-1), F(0)), F(0))], 1),   # x1 = 0 line
    ([((F(1), F(0)), F(0)), ((F(-1), F(0)), F(0)),
      ((F(0), F(1)), F(0)), ((F(0), F(-1)), F(0))], 0),  # the origin point
    ([((F(1), F(1)), F(0))], 2),                          # half of the box
]
for cons, exp in smoke:
    got = e4.dim2d(list(cons) + bcons)
    check(f"smoke dim {cons} -> {exp}", got == exp, f"got {got}")
got = e4.dim2d([((F(1), F(0)), F(-5))] + bcons)
check("smoke empty region -> None", got is None, f"got {got}")

# ================================================ F-1: U1 at NEW nu ======
say("")
say("== F-1 re-derivation checks (U1, NON-DESIGNED nu)")
DS = [F(x) for x in ("-7", "-5", "-4", "-3", "-2", "-3/2", "-1",
                     "-1/2", "0", "1/2", "1", "3/2", "2", "3",
                     "4", "5", "7")]
FINE7 = fine(F(-7), F(7), 112)   # gap 1/8: adversarial fine scan

# nu = 5/4 (not in NUS): corner c = 2(|1-5/4|+|1+5/4|) = 2(1/4+9/4) = 5.
# Predicted walls on [-7,7]: {-4, 4, +5}; -5 shadowed (s1=1 parents dead).
NU = F(5, 4)


def net_at_d1(x, nu=NU):
    return skof(net_gen_units((1, 1), (1, -1), x, 0, nu))[0]


wall_set_check("F-1 nu=5/4 walls on DS line = {-4,4,5}",
               walls_on_line(DS, net_at_d1), {F(-4), F(4), F(5)})
wall_set_check("F-1 nu=5/4 walls on FINE scan = {-4,4,5}",
               walls_on_line(FINE7, net_at_d1), {F(-4), F(4), F(5)})
k5, _ = skof(net_gen_units((1, 1), (1, -1), -5, 0, NU))
k6, _ = skof(net_gen_units((1, 1), (1, -1), -6, 0, NU))
check("F-1 nu=5/4 shadowing class(-5)==class(-6)", k5 == k6,
      "same" if k5 == k6 else "DIFFER")

# nu = -3/2 (not in NUS): corner formula gives c = 2(5/2+1/2) = 6, but the
# box-min vertex of m1 = (1-nu)x1+(1+nu)x2 is (-2, +2) with u2 = -4 < 0
# -> INFEASIBLE in parent (1,1); m1 = u1 + (3/2)u2 >= 0 semidefinite on
# the parent -> NO wall at +6; -6 shadowed by parent death.
# Predicted walls: exactly {-4, 4}.
NU = F(-3, 2)


def net_at_d1b(x, nu=NU):
    return skof(net_gen_units((1, 1), (1, -1), x, 0, nu))[0]


wall_set_check("F-1 nu=-3/2 walls on DS line = {-4,4} (corner +6 ABSENT)",
               walls_on_line(DS, net_at_d1b), {F(-4), F(4)})
wall_set_check("F-1 nu=-3/2 walls on FINE scan = {-4,4}",
               walls_on_line(FINE7, net_at_d1b), {F(-4), F(4)})
kA = skof(net_gen_units((1, 1), (1, -1), F(6), 0, NU))[0]
kB = skof(net_gen_units((1, 1), (1, -1), F(13, 2), 0, NU))[0]
kC = skof(net_gen_units((1, 1), (1, -1), F(11, 2), 0, NU))[0]
check("F-1 nu=-3/2 class(6)==class(6.5)==class(5.5) (no corner wall)",
      kA == kB and kA == kC, f"{kA == kB},{kA == kC}")

# nu = -5/4: c = 2(9/4+1/4) = 5 in scan; same vertex-shadowing -> {-4,4}.
NU = F(-5, 4)


def net_at_d1c(x, nu=NU):
    return skof(net_gen_units((1, 1), (1, -1), x, 0, nu))[0]


wall_set_check("F-1 nu=-5/4 walls on FINE scan = {-4,4} (corner +5 ABSENT)",
               walls_on_line(FINE7, net_at_d1c), {F(-4), F(4)})

# nu = 3: c = 12 outside [-7,7]; predicted {-4, 4}.
NU = F(3)


def net_at_d1d(x, nu=NU):
    return skof(net_gen_units((1, 1), (1, -1), x, 0, nu))[0]


wall_set_check("F-1 nu=3 walls on FINE scan = {-4,4}",
               walls_on_line(FINE7, net_at_d1d), {F(-4), F(4)})

# bloom at nu=0 on an INTERNAL d1 nu-line (U5-style, non-designed d1=-5/2)
NU_LINE = fine(F(-2), F(2), 32)


def net_at_nu(x):
    return skof(net_gen_units((1, 1), (1, -1), F(-5, 2), 0, x))[0]


wall_set_check("F-1 U5-style nu-line at d1=-5/2 (non-designed) = {0}",
               walls_on_line(NU_LINE, net_at_nu), {F(0)})

# registered regression: nu=3/2 -> {-4,4,6} + shadowing (reproducibility)
NU = F(3, 2)


def net_at_d1e(x, nu=NU):
    return skof(net_gen_units((1, 1), (1, -1), x, 0, nu))[0]


wall_set_check("F-1 registered regression nu=3/2 = {-4,4,6}",
               walls_on_line(DS, net_at_d1e), {F(-4), F(4), F(6)})
k6r = skof(net_gen_units((1, 1), (1, -1), -6, 0, NU))[0]
k5r = skof(net_gen_units((1, 1), (1, -1), -5, 0, NU))[0]
check("F-1 registered shadowing class(-6)==class(-5) at nu=3/2",
      k6r == k5r, "same" if k6r == k5r else "DIFFER")

# ================================================ F-2: U2 rotation =======
say("")
say("== F-2 re-derivation checks (U2 rotation, fine scan)")
# m1 = (2-t)x2 - 3; max_B m1 = 2|2-t| - 3 = 0 at t=1/2 (t=7/2 outside
# [0,3]); no other t-dependent degeneracy. Predicted walls: {1/2}.
T_LINE = fine(F(0), F(3), 96)   # gap 1/32


def net_at_t(x):
    return skof(net_gen_units((1, 1), (1, -1 + x), -3, 0, 1))[0]


wall_set_check("F-2 rotation walls on [0,3] fine = {1/2}",
               walls_on_line(T_LINE, net_at_t), {F(1, 2)})
kx = {t: skof(net_gen_units((1, 1), (1, -1 + t), -3, 0, 1))[0]
      for t in (F(7, 8), F(1), F(9, 8), F(15, 8), F(2), F(17, 8))}
check("F-2 axis alignment t=1 inert (classes equal around it)",
      kx[F(7, 8)] == kx[F(1)] == kx[F(9, 8)],
      f"{kx[F(7, 8)] == kx[F(1)]},{kx[F(1)] == kx[F(9, 8)]}")
check("F-2 parallel t=2 inert (classes equal around it)",
      kx[F(15, 8)] == kx[F(2)] == kx[F(17, 8)],
      f"{kx[F(15, 8)] == kx[F(2)]},{kx[F(2)] == kx[F(17, 8)]}")

# ================================================ F-3: U3 dead unit ======
say("")
say("== F-3 re-derivation checks (U3 dead-unit, EXTENDED ranges)")
# dupe line, EXTENDED to nu in [-4,4]: only the bloom at 0.
DUPE_EXT = fine(F(-4), F(4), 64)   # gap 1/8


def net_at_dupe(nu):
    return skof(net_nodupe(nu, nu, -3))[0]


wall_set_check("F-3 dupe line nu in [-4,4] = {0}",
               walls_on_line(DUPE_EXT, net_at_dupe), {F(0)})

# off-diagonal line EXTENDED to nu1 in [-3,3]: blooms at 0,1 + the
# p01==0 terminal coincidence at 2 (nu2=-1 in (+,-)).
OFF_EXT = fine(F(-3), F(3), 96)   # gap 1/16


def net_at_off(x):
    return skof(net_nodupe(x, 1 - x, -3))[0]


wall_set_check("F-3 off-diagonal nu1 in [-3,3] = {0,1,2}",
               walls_on_line(OFF_EXT, net_at_off), {F(0), F(1), F(2)})

# anatomy at a NON-designed point on the line: (nu1,nu2)=(-1/4,5/4).
# Predict: FD = 8 p00 paths (all terminal 0) + p01 (1,0,1) with
# terminal (1-nu1)x2 = (5/4)x2; p00 merged terminal disjoint from p01.
_, st = skof(net_nodupe(F(-1, 4), F(5, 4), -3))
fd = sorted(st["fd"])
hand = sorted([((0, 0), tuple(t)) for t in product((0, 1), repeat=3)]
              + [((0, 1), (1, 0, 1))])
check("F-3 anatomy at (-1/4,5/4): FD = 8 p00 + p01(1,0,1)", fd == hand,
      "9/9 as derived" if fd == hand else f"machinery {fd}")
p00_terms = {st["terms"][p] for p in fd if p[0] == (0, 0)}
p01_terms = {st["terms"][p] for p in fd if p[0] == (0, 1)}
check("F-3 anatomy: p00 ONE terminal, disjoint from p01; p01 x2-coeff 5/4",
      len(p00_terms) == 1 and p00_terms.isdisjoint(p01_terms)
      and next(iter(p01_terms))[0][0][1] == F(5, 4),
      f"|p00|={len(p00_terms)}, p01={next(iter(p01_terms))}")

# ================================================ F-4: U4 anatomy ========
say("")
say("== F-4 re-derivation checks (U4 quadrant law at NON-DESIGNED points)")


def u4_point(name, nu1, nu2, p01_bits, p11_live, sizes, p01_merge):
    """p01_merge: None (singleton), a p11 t-triple, or 'both' (dupe
    3-group: p01 + p11(1,1,1) + p11(0,0,1), all terminal x2)."""
    _, st = skof(net_nodupe(nu1, nu2, 0))
    fd = sorted(st["fd"])
    p00 = sorted([((0, 0), tuple(t)) for t in product((0, 1), repeat=3)])
    p10 = sorted([((1, 0), (1, 1, 0)), ((1, 0), (1, 1, 1))])
    p01 = [((0, 1), tuple(p01_bits))]
    p11 = [((1, 1), tuple(t)) for t in p11_live]
    pred_fd = sorted(p00 + p10 + p01 + p11)
    check(f"F-4 {name} FD set (derived)", fd == pred_fd,
          "match" if fd == pred_fd else f"machinery={fd}")
    groups = defaultdict(list)
    for p in fd:
        groups[st["terms"][p]].append(p)
    gsets = {frozenset(v) for v in groups.values()}
    got_sizes = sorted(len(g) for g in gsets)
    check(f"F-4 {name} group sizes (derived {sorted(sizes)})",
          got_sizes == sorted(sizes), f"machinery {got_sizes}")
    t0_group = frozenset(tuple(p) for p in p00 + p10)
    check(f"F-4 {name} zero-terminal group = 10 paths", t0_group in gsets,
          f"sizes {got_sizes}")
    # terminal closed forms: out = t1*z1 - t2*z2 + t3*z3 with
    # z1 = s1*x1 - nu1*s2*x2 etc. per parent:
    #   p11: coeffs (t1-t2, -nu1*t1+nu2*t2+t3)
    #   p01: coeffs (0, -nu1*t1+nu2*t2+t3)   [s1=0 masks x1]
    #   p10: coeffs (0, 0)                   [z1=z2=x1, z3=0 -> cancels]
    #   p00: coeffs (0, 0)
    ok = True
    for (par, t) in fd:
        tk = st["terms"][(par, t)]
        c1, c2 = tk[0][0]
        if par == (1, 1):
            want = (t[0] - t[1], -nu1 * t[0] + nu2 * t[1] + t[2])
        elif par == (0, 1):
            want = (0, -nu1 * t[0] + nu2 * t[1] + t[2])
        else:
            want = (0, 0)
        if (c1, c2) != want:
            ok = False
            say(f"    term mismatch {(par, t)}: got {(c1, c2)} want {want}")
    check(f"F-4 {name} all FD terminals match closed forms", ok, "")
    if p01_merge == "both":
        g3 = frozenset([((0, 1), tuple(p01_bits)), ((1, 1), (1, 1, 1)),
                        ((1, 1), (0, 0, 1))])
        check(f"F-4 {name} 3-group p01+p11(1,1,1)+p11(0,0,1) (all x2)",
              g3 in gsets, f"sizes {got_sizes}")
    elif p01_merge is None:
        g1 = frozenset([((0, 1), tuple(p01_bits))])
        check(f"F-4 {name} p01 singleton", g1 in gsets, f"sizes {got_sizes}")
    else:
        g2 = frozenset([((0, 1), tuple(p01_bits)),
                        ((1, 1), tuple(p01_merge))])
        check(f"F-4 {name} p01 merges with p11{p01_merge}", g2 in gsets,
              f"sizes {got_sizes}")


# (+,+), nu1<nu2, NON-designed: (2,5)
u4_point("(nu1,nu2)=(2,5) [(+,+)]", F(2), F(5), (0, 0, 1),
         [(1, 1, 1), (1, 0, 1), (0, 0, 1)], [2, 10, 1, 1], (0, 0, 1))
# (+,+) dupe, NON-designed: (3,3): live {(1,1,1),(0,0,1)}; ALL of
# p01, p11(1,1,1), p11(0,0,1) have terminal x2 -> 3-group; sizes [3,10]
u4_point("(nu1,nu2)=(3,3) [(+,+) dupe]", F(3), F(3), (0, 0, 1),
         [(1, 1, 1), (0, 0, 1)], [3, 10], "both")
# (-,-), NON-designed: (-3,-5)
u4_point("(nu1,nu2)=(-3,-5) [(-,-)]", F(-3), F(-5), (1, 1, 1),
         [(1, 1, 1)], [2, 10], (1, 1, 1))
# (-,+), NON-designed: (-5/2,1/3)
u4_point("(nu1,nu2)=(-5/2,1/3) [(-,+)]", F(-5, 2), F(1, 3), (1, 0, 1),
         [(1, 1, 1), (1, 0, 1)], [1, 1, 1, 10], None)
# (+,-), NON-designed: (1/3,-5/2)
u4_point("(nu1,nu2)=(1/3,-5/2) [(+,-)]", F(1, 3), F(-5, 2), (0, 1, 1),
         [(1, 1, 1), (0, 1, 1)], [1, 1, 1, 10], None)
say("   (p(1,0) dupe structural: z1=z2=x1 verified inside all 5 FD-set checks)")

# ================================================ F-5: U4 sweeps ==========
say("")
say("== F-5 re-derivation checks (v3-1 law on NON-DESIGNED sweeps)")
# NOTE (spike nature, discovered in this audit): the coincidence walls
# (nu2 = -1 in (+,-); nu2 = nu1-1 global) are ISOLATED on-wall classes:
# class(wall - eps) == class(wall + eps) != class(wall). The
# consecutive-sample wall harness sees them ONLY if a sample lands
# exactly on the locus. Registered sweeps used 1/8 grids (all loci are
# 1/8 multiples); these NEW sweeps must do the same.
# nu1=2 (never measured): walls {-1 (p01==0 spike in (+,-)), 0 (bloom),
# 1 (global nu2=nu1-1 spike), 2 (dupe in (+,+), through-going)};
# nothing at 3 (=nu1+1, dead path)
S1 = fine(F(-2), F(7, 2), 44)   # gap 1/8; -1, 0, 1, 2, 3 are samples


def net_at_s_nu1_2(x):
    return skof(net_nodupe(F(2), x, 0))[0]


wall_set_check("F-5 sweep nu1=2 (nu2 in [-2,7/2], 1/8 grid) = {-1,0,1,2}",
               walls_on_line(S1, net_at_s_nu1_2),
               {F(-1), F(0), F(1), F(2)})

# nu1=-2 (never measured): walls {-3 (global spike: p11(1,1,1)==0 AND
# p01(-,-)==0 coincide), 0 (bloom)}; dupe -2 NOT a wall;
# nu2=-1 gate dead (nu1<0).
S2 = fine(F(-7, 2), F(2), 44)   # gap 1/8; -3, -2, -1, 0 are samples


def net_at_s_nu1_m2(x):
    return skof(net_nodupe(F(-2), x, 0))[0]


wall_set_check("F-5 sweep nu1=-2 (nu2 in [-7/2,2], 1/8 grid) = {-3,0}",
               walls_on_line(S2, net_at_s_nu1_m2), {F(-3), F(0)})

# explicit spike-nature documentation (first principles + machinery):
# at the coincidence walls the two sides have EQUAL classes.
for (a, w) in ((F(2), F(-1)), (F(2), F(1)), (F(-2), F(-3))):
    eps = F(1, 64)
    k_lo = skof(net_nodupe(a, w - eps, 0))[0]
    k_hi = skof(net_nodupe(a, w + eps, 0))[0]
    k_on = skof(net_nodupe(a, w, 0))[0]
    check(f"F-5 spike at ({a},{w}): sides equal, on-wall differs",
          k_lo == k_hi and k_on != k_lo,
          f"sides-equal={k_lo == k_hi}, on-differs={k_on != k_lo}")

# dupe inertness in (-,-) at a NON-designed dupe point (nu1=nu2=-2):
kdm = skof(net_nodupe(F(-2), F(-2), 0))[0]
kdm_lo = skof(net_nodupe(F(-2), F(-2) - F(1, 64), 0))[0]
kdm_hi = skof(net_nodupe(F(-2), F(-2) + F(1, 64), 0))[0]
check("F-5 dupe -2 in (-,-) NOT a wall (class equal to both sides)",
      kdm_lo == kdm == kdm_hi,
      f"{kdm_lo == kdm},{kdm == kdm_hi}")

# nu1=1/2 EXTENDED to nu2 in [-3,3]: {-1, -1/2 (global), 0, 1/2 (dupe)}
S3 = fine(F(-3), F(3), 96)


def net_at_s_half(x):
    return skof(net_nodupe(F(1, 2), x, 0))[0]


wall_set_check("F-5 sweep nu1=1/2 EXTENDED (nu2 in [-3,3]) = {-1,-1/2,0,1/2}",
               walls_on_line(S3, net_at_s_half),
               {F(-1), F(-1, 2), F(0), F(1, 2)})

# registered regressions (reproducibility): nu1=1 -> {-1,0,1}; nu1=-1 -> {-2,0}
SWEEP = fine(F(-2), F(2), 32)


def net_at_s_r1(x):
    return skof(net_nodupe(F(1), x, 0))[0]


wall_set_check("F-5 registered regression sweep nu1=1 = {-1,0,1}",
               walls_on_line(SWEEP, net_at_s_r1), {F(-1), F(0), F(1)})


def net_at_s_r2(x):
    return skof(net_nodupe(F(-1), x, 0))[0]


wall_set_check("F-5 registered regression sweep nu1=-1 = {-2,0}",
               walls_on_line(SWEEP, net_at_s_r2), {F(-2), F(0)})

# ================================================ F-6 counts =============
say("")
say("== F-6 class counts (reproducibility + re-measure)")
NUS = [F(x) for x in ("-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2")]
u1_classes = defaultdict(int)
for d1 in DS:
    for nu in NUS:
        k, _ = skof(net_gen_units((1, 1), (1, -1), d1, 0, nu))
        u1_classes[k] += 1
check("F-6 U1 grid classes = 14", len(u1_classes) == 14,
      f"measured {len(u1_classes)}")
u3_classes = defaultdict(int)
for nu1 in NUS:
    for nu2 in NUS:
        k, _ = skof(net_nodupe(nu1, nu2, -3))
        u3_classes[k] += 1
check("F-6 U3 grid classes = 12", len(u3_classes) == 12,
      f"measured {len(u3_classes)}")
u4_classes = defaultdict(int)
for nu1 in NUS:
    for nu2 in NUS:
        k, _ = skof(net_nodupe(nu1, nu2, 0))
        u4_classes[k] += 1
check("F-6 U4 grid classes = 17 (recorded)", len(u4_classes) == 17,
      f"measured {len(u4_classes)}")

# ================================================= summary ===============
say("")
n_ok = sum(1 for _, ok in RESULTS if ok)
n_bad = sum(1 for _, ok in RESULTS if not ok)
say(f"AUDIT CHECK SUMMARY: {n_ok} OK, {n_bad} BAD ({len(RESULTS)} checks)")
for name, ok in RESULTS:
    if not ok:
        say(f"  BAD: {name}")

with open(os.path.join(HERE, "e24_verify_output.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
say("log written: audits/scratch-critic/e24_verify_output.txt")
