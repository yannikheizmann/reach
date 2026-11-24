#!/usr/bin/env python3
"""M007 follow-on (c): the Λ-certificate machine scanner.

PURPOSE: machine-verify Theorem 1's content on the exp-022
registered wall instances:
  (a) each line's wall set matches the exp-022 run-3 registered
      result (independent re-derivation);
  (b) P1: at every class wall w, at least one Λ-certificate present
      at w FAILS to persist to the sampled neighbors w ± 1/4
      (sampled contrapositive of M007 Prop 2);
  (c) P3: the non-persisting certificate TYPES at each wall match
      the M007 §7 hand typing (extras printed as data);
  (d) P4: at the registered SHADOWED Λ-points, a non-persisting
      certificate is present while the class is CONSTANT across;
  (e) P2 (observational): at non-wall grid points, present
      certificates persist to both neighbors (an exception = an
      isolated shadowed Λ-point — data, not a theory violation:
      Theorem 1 is one-directional);
  (f) SELF-CHECK on every net: my FD-terminal merge partition
      (by POSITIVE-SCALE classes of the output terminal forms)
      equals the machinery's registered partition.

CONVENTION DISCOVERY (this session, recorded before the run): the
registered instrument's term keys group terminals by equality UP TO
POSITIVE SCALE (verified directly against the machinery:
+½x₂ merges with x₂; −½x₂ does not; ≡ 0 is its own class). The
scanner's term certificates therefore use positive-scale classes;
M007 §1/§4 will be amended accordingly (Λ_term := positive
proportionality ∪ zero terminals).

PREDICTIONS (registered BEFORE this run; from M007 §7 + exp-022
run-3 registered data):
  L-P probe c-line [2,3,1,1], u₃ = x₁+x₂−c:
      walls {−4,−2,0,2,4}; each typed conc.
  L-B U1 δ₁-line at ν=3/2: walls {−4,4,6}, each typed conc;
      SHADOW at −6 (conc present, class constant).
  L-C U5 ν-line at δ₁=−1: walls {0}, typed pair.
  L-D U3 dupe-line net_nodupe(ν,ν,−3): walls {0}, typed pair
      (bloom; the structural dupe z₁≡z₂ must appear as a
      PERSISTING pair certificate at every point).
  L-E U3 off-diagonal net_nodupe(x, 1−x, −3): walls {0,1,2};
      0 typed pair (bloom ν₁=0), 1 typed pair (bloom ν₂=0),
      2 typed term (ν₂=−1: p(0,1)(1,1,1) terminal ≡ 0; the
      pair ż₂∝ż₃ at (0,1) masks also expected as data).
  L-F v3 sweep net_nodupe(1, ν₂, 0): walls {−1,0,1};
      −1 typed term (p(0,1)(1,1,0) ≡ 0), 0 typed pair AND zero
      AND term (bloom ν₂=0; masked ż₂ ≡ 0 at s₁=0 masks;
      ν₂=ν₁−1=0 global coincidence), 1 typed pair (dupe).
  L-G v3 sweep net_nodupe(−1, ν₂, 0): walls {−2,0};
      −2 typed term (ν₂=ν₁−1), 0 typed pair (bloom);
      SHADOW at ν₂=−1 (the dupe in (−,−): non-persisting pair
      certificate present, class constant — the scale-merger of
      the (1,1,1) terminal with x₂ persists on both sides, so no
      term-certificate appears there).
  L-I v2-record line net_nodupe(1/2, ν₂, 0): walls {−1/2,0,1/2};
      −1/2 typed term (ν₂=ν₁−1), 0 typed pair AND zero (bloom),
      1/2 typed pair (dupe). (ν₂=−1 is NOT a wall here: no
      integer solution joins the zero class at ν₁=1/2.)

A P1 failure would refute the sampled reading of Theorem 1/Prop 2
on that instance; a P3 mismatch corrects the §7 hand table; a
self-check mismatch invalidates the scanner's conventions.
Exact Fractions; CPU-only; ε = 1/4; bisection depth 20.
"""
import importlib.util
import os
import sys
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP22 = os.path.normpath(os.path.join(HERE, "..", "experiments",
                                      "exp-022-general-unit-walls"))
sys.path.insert(0, EXP22)

spec = importlib.util.spec_from_file_location("probe",
                                              os.path.join(EXP22, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe"] = P
spec.loader.exec_module(P)
L, rp = P.L, P.rp


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


# ------------------------------------------------------------- nets --

def net_gen_units(r1, r2, d1, d2, nu):
    return rp.Net([2, 2, 3, 1], [
        ([[F(r1[0]), F(r1[1])], [F(r2[0]), F(r2[1])]], [F(d1), F(d2)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_nodupe(nu1, nu2, d1):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_conc(c):
    return rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(0), F(1)], [F(1), F(1)]],
         [F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


# ----------------------------------------------------------- forms --

BOX = [("bx1n", (F(1), F(0), F(-2)), F(-1)),
       ("bx1p", (F(1), F(0), F(2)), F(1)),
       ("bx2n", (F(0), F(1), F(-2)), F(-1)),
       ("bx2p", (F(0), F(1), F(2)), F(1))]


def scale(c, f):
    return (c * f[0], c * f[1], c * f[2])


def addf(f, g):
    return (f[0] + g[0], f[1] + g[1], f[2] + g[2])


def is_zero(f):
    return f[0] == 0 and f[1] == 0 and f[2] == 0


def ratio(g, h):
    """λ with h = λg if proportional (g, h nonzero), else None."""
    for i in range(3):
        if g[i] != 0:
            lam = h[i] / g[i]
            if scale(lam, g) == h:
                return lam
            return None
    return None


def pos_class(f):
    """Positive-scale canonical class of a form (zero -> 'ZERO')."""
    for c in f:
        if c != 0:
            return scale(F(1) / c, f)
    return "ZERO"


def concurrent(g, h, k):
    """Three nonzero pairwise-non-proportional forms, lines concurrent."""
    det = g[0] * h[1] - g[1] * h[0]
    if det == 0:
        return False  # parallel pair: no common point
    x = (g[2] * h[1] - g[1] * h[2]) / det
    y = (g[0] * h[2] - g[2] * h[0]) / det
    return k[0] * x + k[1] * y + k[2] == 0


def certificates(net):
    """(certs, key, st): Λ-certificates + registered class key."""
    st = L.structure(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    rows0, b0 = net.layers[0]
    rows1, b1 = net.layers[1]
    out_rows, out_biases = net.layers[2]
    out_row = out_rows[0]   # the single output row
    out_bias = out_biases[0]
    u = [(rows0[i][0], rows0[i][1], b0[i]) for i in range(n1)]

    certs = set()
    for s in product((0, 1), repeat=n1):
        sg = [2 * bit - 1 for bit in s]
        u_entries = [("u%d" % i, scale(sg[i], u[i]), F(1))
                     for i in range(n1)]
        mz = []
        for j in range(n2):
            f = (F(0), F(0), b1[j])
            for i in range(n1):
                f = addf(f, scale(rows1[j][i] * sg[i], u[i]))
            mz.append(f)
        lists = {("P", s): u_entries + BOX}
        for t in product((0, 1), repeat=n2):
            tg = [2 * bit - 1 for bit in t]
            lists[("T", s, t)] = (u_entries
                                  + [("z%d" % j, mz[j], tg[j])
                                     for j in range(n2)] + BOX)
        for mask, entries in lists.items():
            for idx, (fid, f, sg_i) in enumerate(entries):
                if is_zero(f):
                    certs.add(("zero", mask, fid))
            nz = [(i, e) for i, e in enumerate(entries)
                  if not is_zero(e[1])]
            for a in range(len(nz)):
                for b in range(a + 1, len(nz)):
                    (ia, (fida, fa, sa)), (ib, (fidb, fb, sb)) = \
                        nz[a], nz[b]
                    lam = ratio(fa, fb)
                    if lam is not None and sa * sb * lam < 0:
                        certs.add(("pair", mask, min(fida, fidb),
                                   max(fida, fidb)))
            for a in range(len(nz)):
                for b in range(a + 1, len(nz)):
                    for c in range(b + 1, len(nz)):
                        fa, fb, fc = nz[a][1][1], nz[b][1][1], nz[c][1][1]
                        if (ratio(fa, fb) is None and ratio(fa, fc) is None
                                and ratio(fb, fc) is None
                                and concurrent(fa, fb, fc)):
                            ids = tuple(sorted([nz[a][1][0], nz[b][1][0],
                                                nz[c][1][0]]))
                            certs.add(("conc", mask, ids))

    # term certificates + self-check partition
    fd = st["fd"]
    mine = {}
    for p in fd:
        s, t = p
        sg = [2 * bit - 1 for bit in s]
        tg = [2 * bit - 1 for bit in t]
        f = (F(0), F(0), out_bias)
        for j in range(n2):
            mzj = (F(0), F(0), b1[j])
            for i in range(n1):
                mzj = addf(mzj, scale(rows1[j][i] * sg[i], u[i]))
            f = addf(f, scale(out_row[j] * tg[j], mzj))
        mine[p] = pos_class(f)
    my_groups = {}
    for p in fd:
        my_groups.setdefault(mine[p], set()).add(p)
    mach_groups = {}
    for p in fd:
        mach_groups.setdefault(st["terms"][p], set()).add(p)
    ok = (sorted(tuple(sorted(g)) for g in my_groups.values())
          == sorted(tuple(sorted(g)) for g in mach_groups.values()))
    for g in my_groups.values():
        if len(g) >= 2:
            certs.add(("term", frozenset(g)))
    return certs, P.struct_key(st), ok


# ------------------------------------------------------------- scan --

def scan_line(name, builder, grid, walls_pred, types_pred, shadows,
              cache):
    def at(p):
        if p not in cache:
            cache[p] = certificates(builder(p))
        return cache[p]

    keys = [at(p)[1] for p in grid]
    brackets = []
    for i in range(1, len(grid)):
        lo, hi = grid[i - 1], grid[i]
        if keys[i - 1] == keys[i]:
            continue
        klo = keys[i - 1]
        for _ in range(20):
            mid = (lo + hi) / 2
            if at(mid)[1] == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    unmatched = [b for b in brackets
                 if not any(b[0] <= w <= b[1] for w in walls_pred)]
    missing = [w for w in walls_pred
               if not any(b[0] <= w <= b[1] for b in brackets)]
    n_brackets_ok = (len(brackets) == 2 * len(walls_pred)
                     and not unmatched and not missing)

    fails = []
    print(f"\n== {name}: brackets={len(brackets)} "
          f"(expected {2*len(walls_pred)}), unmatched={unmatched}, "
          f"missing={missing} -> "
          f"{'PASS' if n_brackets_ok else 'FAIL'}")
    if not n_brackets_ok:
        fails.append(f"{name}: bracket mismatch {brackets}")

    eps = F(1, 4)
    for w in sorted(walls_pred):
        cw = at(w)[0]
        cm, cp = at(w - eps)[0], at(w + eps)[0]
        nonpers = cw - (cm & cp)
        types = {c[0] for c in nonpers}
        want = types_pred[w]
        ok_t = want <= types and nonpers
        print(f"   wall {w}: non-persisting certs: "
              f"{len(nonpers)}, types={sorted(types)}; expected "
              f"{sorted(want)} -> {'PASS' if ok_t else 'FAIL'}")
        if not ok_t:
            fails.append(f"{name} wall {w}: types {types} !⊇ {want}")
        for c in sorted(nonpers, key=str)[:3]:
            print(f"      e.g. {c}")

    for w, wtypes in shadows.items():
        cw = at(w)[0]
        cm, cp = at(w - eps)[0], at(w + eps)[0]
        nonpers = cw - (cm & cp)
        types = {c[0] for c in nonpers}
        const = at(w - eps)[1] == at(w)[1] == at(w + eps)[1]
        ok_s = bool(nonpers) and wtypes <= types and const
        print(f"   shadow {w}: non-persisting certs: {len(nonpers)}, "
              f"types={sorted(types)}, class constant={const} -> "
              f"{'PASS' if ok_s else 'FAIL'}")
        if not ok_s:
            fails.append(f"{name} shadow {w}: certs={len(nonpers)}, "
                         f"types={types}, const={const}")

    # P2 (observational): persistence at non-wall grid points
    h = grid[1] - grid[0]
    exceptions = []
    for i in range(1, len(grid) - 1):
        p = grid[i]
        if any(abs(p - w) < 2 * h for w in walls_pred):
            continue
        cp_, c0, cn = at(p - h)[0], at(p)[0], at(p + h)[0]
        if not (c0 <= cp_ & cn):
            exceptions.append((p, sorted(c0 - (cp_ & cn), key=str)[:2]))
    print(f"   P2 persistence: {len(exceptions)} exception(s) "
          f"at non-wall points"
          + (f": {exceptions}" if exceptions else " (none)"))
    return fails


def main():
    cache = {}
    all_fails = []
    selfcheck_bad = []

    orig_certs = certificates

    def certificates_checked(net):
        certs, key, ok = orig_certs(net)
        if not ok:
            selfcheck_bad.append(True)
        return certs, key, ok

    # wrap: reuse certificates_checked in scan via monkey-patch-free
    # approach: scan_line calls at() -> certificates(); rebind the
    # global used by at()
    globals_this = sys.modules[__name__].__dict__
    globals_this["certificates"] = certificates_checked

    EPS = F(1, 4)
    lines = [
        ("L-P probe c-line", lambda c: net_conc(c),
         fine(F(-6), F(6), 48),
         {F(-4): {"conc"}, F(-2): {"conc"}, F(0): {"conc"},
          F(2): {"conc"}, F(4): {"conc"}}, {}),
        ("L-B U1 d1-line nu=3/2",
         lambda d: net_gen_units((1, 1), (1, -1), d, 0, F(3, 2)),
         fine(F(-7), F(7), 56),
         {F(-4): {"conc"}, F(4): {"conc"}, F(6): {"conc"}},
         {F(-6): {"conc"}}),
        ("L-C U5 nu-line d1=-1",
         lambda v: net_gen_units((1, 1), (1, -1), -1, 0, v),
         fine(F(-2), F(2), 32), {F(0): {"pair"}}, {}),
        ("L-D U3 dupe-line", lambda v: net_nodupe(v, v, -3),
         fine(F(-2), F(2), 32), {F(0): {"pair"}}, {}),
        ("L-E U3 off-diagonal", lambda x: net_nodupe(x, 1 - x, -3),
         fine(F(-1), F(2), 24),
         {F(0): {"pair"}, F(1): {"pair"}, F(2): {"term"}}, {}),
        ("L-F v3 sweep nu1=1", lambda v: net_nodupe(1, v, 0),
         fine(F(-2), F(2), 32),
         {F(-1): {"term"}, F(0): {"pair", "zero", "term"},
          F(1): {"pair"}}, {}),
        ("L-G v3 sweep nu1=-1", lambda v: net_nodupe(-1, v, 0),
         fine(F(-2), F(2), 32),
         {F(-2): {"term"}, F(0): {"pair"}}, {F(-1): {"pair"}}),
        ("L-I v2-record nu1=1/2", lambda v: net_nodupe(F(1, 2), v, 0),
         fine(F(-2), F(2), 32),
         {F(-1, 2): {"term"}, F(0): {"pair", "zero"},
          F(1, 2): {"pair"}}, {}),
    ]
    for name, builder, grid, types_pred, shadows in lines:
        all_fails += scan_line(name, builder, grid, set(types_pred),
                               types_pred, shadows, cache)

    print("\n== SELF-CHECK: my positive-scale terminal partition == "
          f"machinery partition on every net: "
          f"{'PASS' if not selfcheck_bad else 'FAIL ' + str(len(selfcheck_bad))}"
          f" ({len(cache)} nets)")
    if selfcheck_bad:
        all_fails.append("self-check mismatches: %d" % len(selfcheck_bad))

    print(f"\nRESULT: {'ALL PASS' if not all_fails else 'FAIL: ' + str(all_fails)}")
    return 0 if not all_fails else 1


if __name__ == "__main__":
    sys.exit(main())
