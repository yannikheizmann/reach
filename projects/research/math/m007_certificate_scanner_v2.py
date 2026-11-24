#!/usr/bin/env python3
"""M007 follow-on (c): the Λ-certificate machine scanner — v2.

V1 POST-MORTEM (run-1 preserved in m007_certificate_scanner-run1.txt):
three harness defects invalidated everything except the L-P line
(which ran first on a fresh cache and PASSED: brackets 10/10, all
five walls typed conc, P2 zero exceptions):
  (i) the net cache was keyed by parameter value only, shared
      across lines — L-P's grid (multiples of 1/4 in [-6,6])
      collided with every later line's grid, so L-B..L-I evaluated
      probe nets: garbage brackets, garbage certificates, and a
      bogus "shadow class-constant=False" at L-B -6.
  (ii) the certificate model used SIGN-masking (m_i = s_i u_i with
      s in {±1}); the machinery uses BIT-masking: reading
      e2b.transition() (dead feeders skipped: `if s:`) and
      e2b.unit_cons_from_state() proves the masked form is
      z_j^s = Σ_i w_ji·s_i·u_i + β_j with s_i ∈ {0,1}, bit 0
      contributes NOTHING (a zero form gives a vacuous constraint:
      machine-confirmed: probe path ((0,0,0),(0,)) is FD).
  (iii) the terminal used τ_j = ±1 orientations; the machinery's
      terminal (the DADD transported output state, e2b.transition
      at the output layer) is T_{s,t} = Σ_{j: t_j=1} out_j·ż_j^s +
      b_out — the t-BITS are 0/1 multiplicands. Machine-confirmed:
      at net_nodupe(2,-1,-3) the p(0,1)-FD terminal is (ν₂+1)x₂,
      ≡ 0 at ν₂ = -1 (the F-3 registered p01≡0 wall).
  The v1 session note "term keys are positive-scale classes" is
  RETRACTED: it was an artifact of defect (ii) — with bit-masking
  the tested merges are EXACT equalities (7/8·x₂ = 7/8·x₂), and
  the DADD state key is the exact (rows, biases) tuple. M007 §1
  (sign-masking) requires a dated erratum; Theorem 1's proof
  structure is model-agnostic (finite constraint lists) and
  survives the corrected model, with one essential refinement:
  Λ_zero must be non-structural (structural zero forms — e.g.
  ż₃ ≡ 0 at every s₂=0 mask at every θ — would otherwise put all
  of Θ in Λ_zero and make Θ∖Λ empty).

CORRECTED MODEL (v2; matches exp-015 machinery exactly):
  parent list G_s  = {(u_i, σ_i) : σ_i = +1 if s_i=1 else −1} ∪ BOX
  path list  G_{s,t} = G_s ∪ {(ż_j^s, τ_j) : τ_j = +1 if t_j=1 else −1}
  ż_j^s = Σ_{i: s_i=1} w_ji u_i + β_j   (bit-masked)
  T_{s,t} = Σ_{j: t_j=1} out_j·ż_j^s + b_out   (bit-masked)
  term certificate = FD merge group by EXACT T equality
  (self-check: my grouping == machinery st["terms"] grouping on
  every net — hard gate).

CHECKS:
  hard: (a) bracket/wall-set per line = registered exp-022 data;
        (b) P1: at every wall w, certs(w) − (certs(w−¼) ∩
        certs(w+¼)) ≠ ∅ (sampled Theorem-1/Prop-2 contrapositive);
        (c) shadows: non-persisting certs present AND class
        constant across; (d) self-check.
  soft (corrections, not failures): (e) P3 wall types ⊆ found;
        (f) P2 exceptions ⊇ predicted isolated shadowed Λ-points,
        extras printed as data (Theorem 1 is one-directional; an
        isolated certificate at a non-wall point is a shadowed
        Λ-point, not a violation).

V2 PREDICTIONS (registered BEFORE run-2; derived from the
corrected bit model + exp-022 run-3 registered data + F-4/F-5
machine-verified laws):
  L-P probe c-line [2,3,1,1]: walls {−4,−2,0,2,4}, all conc.
  L-B U1 δ₁-line ν=3/2: walls {−4,4,6} conc; shadow −6 (conc,
    class constant); isolated P2 exception at δ₁=0 (u₀'s line
    x₁+x₂=0 through (2,−2) and (−2,2): conc cert, class constant).
  L-C U5 ν-line δ₁=−1 (dupe reader): wall {0}: types pair+zero+term
    (bloom; s₁=0-mask zeros; the four (0,1)-FD paths share T=u₁
    exactly at ν=0). Isolated P2 exceptions at ν=±¼ (masked
    ż₁=ż₂ corner events).
  L-D U3 dupe-line net_nodupe(ν,ν,−3): wall {0}: pair+zero+term
    (same anatomy). Isolated P2 exceptions at ν=±½.
  L-E U3 off-diagonal net_nodupe(x,1−x,−3), grid [−2,3]: walls
    {0,1,2}: 0 and 1 pair+zero+term (blooms ν₁=0 / ν₂=0); 2
    term+pair (p01 terminal (ν₂+1)x₂ ≡ 0; ż₂=ż₃ pair at (0,1)).
    Isolated P2 exceptions at x ∈ {−3/2,−1/2,1/2,3/2,5/2} (ż
    corner events; x=1/2 also hosts the off-diagonal dupe pair
    certs — the registered dupe shadow on this line).
  L-F v3 sweep net_nodupe(1,ν₂,0): walls {−1,0,1}: −1 term+pair;
    0 pair+zero+term (bloom + ν₂=ν₁−1 coincidence); 1 pair+term
    (dupe in (+,+): live-set 3→2 + (1,1,1)≡(0,0,1) merge).
  L-G v3 sweep net_nodupe(−1,ν₂,0): walls {−2,0}: −2 term
    (ν₂=ν₁−1); 0 pair+zero+term (bloom; at ν₂=0 both t₂ bits live
    with T=2u₂). Shadow at ν₂=−1 (the dupe in (−,−): pair certs,
    class constant). Isolated P2 exception at x=1 (ż₂ corner).
  L-I v2-record line net_nodupe(½,ν₂,0): walls {−½,0,½}: −½ term;
    0 pair+zero+term; ½ pair+term (dupe in (+,+)). Isolated P2
    exceptions at x=−1 and x=1 (ż₂ corner events).

Exact Fractions; CPU-only; ε=¼; bisection depth 20; per-line
net caches.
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


def concurrent(g, h, k):
    """Three nonzero pairwise-non-proportional forms, lines concurrent."""
    det = g[0] * h[1] - g[1] * h[0]
    if det == 0:
        return False  # parallel pair: no common point
    x = (g[2] * h[1] - g[1] * h[2]) / det
    y = (g[0] * h[2] - g[2] * h[0]) / det
    return k[0] * x + k[1] * y + k[2] == 0


def certificates(net):
    """(certs, key, selfcheck_ok) under the corrected bit model."""
    st = L.structure(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    rows0, b0 = net.layers[0]
    rows1, b1 = net.layers[1]
    out_rows, out_biases = net.layers[2]
    out_row, out_bias = out_rows[0], out_biases[0]
    u = [(rows0[i][0], rows0[i][1], b0[i]) for i in range(n1)]

    certs = set()
    for s in product((0, 1), repeat=n1):
        u_entries = [("u%d" % i, u[i], F(1) if s[i] else F(-1))
                     for i in range(n1)]
        mz = []
        for j in range(n2):
            f = (F(0), F(0), b1[j])
            for i in range(n1):
                if s[i]:
                    f = addf(f, scale(rows1[j][i], u[i]))
            mz.append(f)
        lists = {("P", s): u_entries + BOX}
        for t in product((0, 1), repeat=n2):
            tg = [2 * bit - 1 for bit in t]
            lists[("T", s, t)] = (u_entries
                                  + [("z%d" % j, mz[j], tg[j])
                                     for j in range(n2)] + BOX)
        for mask, entries in lists.items():
            for (fid, f, sg_i) in entries:
                if is_zero(f):
                    certs.add(("zero", mask, fid))
            nz = [(i, e) for i, e in enumerate(entries)
                  if not is_zero(e[1])]
            for a in range(len(nz)):
                for b in range(a + 1, len(nz)):
                    (fida, fa, sa), (fidb, fb, sb) = nz[a][1], nz[b][1]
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

    # term certificates + self-check (EXACT bit-masked terminals)
    fd = st["fd"]
    mine = {}
    for p in fd:
        s, t = p
        f = (F(0), F(0), out_bias)
        for j in range(n2):
            if t[j]:
                mzj = (F(0), F(0), b1[j])
                for i in range(n1):
                    if s[i]:
                        mzj = addf(mzj, scale(rows1[j][i], u[i]))
                f = addf(f, scale(out_row[j], mzj))
        mine[p] = f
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
              p2_pred, cache):
    def at(p):
        k = (name, p)
        if k not in cache:
            cache[k] = certificates(builder(p))
        return cache[k]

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
    n_ok = (len(brackets) == 2 * len(walls_pred)
            and not unmatched and not missing)

    fails, corrections = [], []
    print(f"\n== {name}: brackets={len(brackets)} "
          f"(expected {2 * len(walls_pred)}), unmatched={unmatched}, "
          f"missing={missing} -> {'PASS' if n_ok else 'FAIL'}")
    if not n_ok:
        fails.append(f"{name}: bracket mismatch")

    eps = F(1, 4)
    for w in sorted(walls_pred):
        cw = at(w)[0]
        cm, cp = at(w - eps)[0], at(w + eps)[0]
        nonpers = cw - (cm & cp)
        types = {c[0] for c in nonpers}
        want = types_pred[w]
        ok_t = bool(nonpers) and want <= types
        print(f"   wall {w}: non-persisting certs: {len(nonpers)}, "
              f"types={sorted(types)}; expected {sorted(want)} -> "
              f"{'PASS' if ok_t else 'CORRECTION'}")
        if not nonpers:
            fails.append(f"{name} wall {w}: P1 FAILED (no non-persisting certificate)")
        elif not want <= types:
            corrections.append(f"{name} wall {w}: hand type {sorted(want)} "
                               f"vs machine {sorted(types)}")
        for c in sorted(nonpers, key=str)[:2]:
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
            fails.append(f"{name} shadow {w}")

    # P2 (observational): persistence at non-wall grid points
    h = grid[1] - grid[0]
    exceptions = []
    for i in range(1, len(grid) - 1):
        p = grid[i]
        if any(abs(p - w) < 2 * h for w in walls_pred):
            continue
        cp_, c0, cn = at(p - h)[0], at(p)[0], at(p + h)[0]
        if not (c0 <= cp_ & cn):
            exceptions.append(p)
    missing_exc = [p for p in p2_pred if p not in exceptions]
    print(f"   P2: {len(exceptions)} exception(s): "
          f"{[str(e) for e in exceptions]}; predicted-missing="
          f"{[str(e) for e in missing_exc]}")
    if missing_exc:
        corrections.append(f"{name}: predicted P2 exceptions not observed: "
                          f"{missing_exc}")
    return fails, corrections


def main():
    cache = {}
    all_fails, all_corr = [], []
    selfcheck_bad = []

    orig = certificates

    def checked(net):
        certs, key, ok = orig(net)
        if not ok:
            selfcheck_bad.append(True)
        return certs, key, ok

    globals()["certificates"] = checked

    lines = [
        ("L-P probe c-line", lambda c: net_conc(c),
         fine(F(-6), F(6), 48),
         {F(-4): {"conc"}, F(-2): {"conc"}, F(0): {"conc"},
          F(2): {"conc"}, F(4): {"conc"}}, {}, []),
        ("L-B U1 d1-line nu=3/2",
         lambda d: net_gen_units((1, 1), (1, -1), d, 0, F(3, 2)),
         fine(F(-7), F(7), 56),
         {F(-4): {"conc"}, F(4): {"conc"}, F(6): {"conc"}},
         {F(-6): {"conc"}}, [F(0)]),
        ("L-C U5 nu-line d1=-1",
         lambda v: net_gen_units((1, 1), (1, -1), -1, 0, v),
         fine(F(-2), F(2), 32), {F(0): {"pair", "zero", "term"}},
         {}, [F(-1, 4), F(1, 4)]),
        ("L-D U3 dupe-line", lambda v: net_nodupe(v, v, -3),
         fine(F(-2), F(2), 32), {F(0): {"pair", "zero", "term"}},
         {}, [F(-1, 2), F(1, 2)]),
        ("L-E U3 off-diagonal", lambda x: net_nodupe(x, 1 - x, -3),
         fine(F(-2), F(3), 40),
         {F(0): {"pair", "zero", "term"}, F(1): {"pair", "zero", "term"},
          F(2): {"term", "pair"}}, {},
         [F(-3, 2), F(-1, 2), F(1, 2), F(3, 2), F(5, 2)]),
        ("L-F v3 sweep nu1=1", lambda v: net_nodupe(1, v, 0),
         fine(F(-2), F(2), 32),
         {F(-1): {"term", "pair"}, F(0): {"pair", "zero", "term"},
          F(1): {"pair", "term"}}, {}, []),
        ("L-G v3 sweep nu1=-1", lambda v: net_nodupe(-1, v, 0),
         fine(F(-2), F(2), 32),
         {F(-2): {"term"}, F(0): {"pair", "zero", "term"}},
         {F(-1): {"pair"}}, [F(1)]),
        ("L-I v2-record nu1=1/2", lambda v: net_nodupe(F(1, 2), v, 0),
         fine(F(-2), F(2), 32),
         {F(-1, 2): {"term"}, F(0): {"pair", "zero", "term"},
          F(1, 2): {"pair", "term"}}, {}, [F(-1), F(1)]),
    ]
    for name, builder, grid, types_pred, shadows, p2_pred in lines:
        f, c = scan_line(name, builder, grid, set(types_pred),
                         types_pred, shadows, [F(x) for x in p2_pred],
                         cache)
        all_fails += f
        all_corr += c

    print(f"\n== SELF-CHECK: my exact-terminal partition == machinery "
          f"partition: {'PASS' if not selfcheck_bad else 'FAIL'} "
          f"({len(cache)} nets, {len(selfcheck_bad)} mismatches)")
    if selfcheck_bad:
        all_fails.append("self-check mismatches: %d" % len(selfcheck_bad))

    print(f"\n== CORRECTIONS to the M007 §7 hand table (data, not failures):")
    for c in all_corr:
        print(f"   {c}")
    if not all_corr:
        print("   (none)")
    print(f"\nRESULT: {'ALL PASS' if not all_fails else 'FAIL: ' + str(all_fails)}")
    return 0 if not all_fails else 1


if __name__ == "__main__":
    sys.exit(main())
