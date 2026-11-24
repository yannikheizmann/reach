#!/usr/bin/env python3
"""M007 follow-on (c): the Λ-certificate machine scanner — v3.

V2 POST-MORTEM (run-2 preserved in m007_certificate_scanner_v2-run2.txt):
self-check 1173/1173 PASS (the exact bit-masked terminal model is
machine-verified at scale); L-P, L-B, L-C, L-D, L-E, L-F ALL PASS
(brackets, P1, shadows, types as registered); two hard FAILs and
one code bug:

  (i) L-I REGISTRATION FAIL (genuine, the scanner working as
      designed): the machinery found TWO extra brackets pinched at
      ν₂ = −1 — a WALL my registered wall-set {−1/2, 0, 1/2}
      missed. It is the registered exp-022 F-5 law applied to this
      line: ν₂ = −1 lies in quadrant (+,−) for ν₁ = 1/2, and
      F-5's global law says the p(0,1) FD terminal (ν₂+1)x₂ ≡ 0
      merges into the zero group there (the p01≡0 coincidence,
      the same mechanism as L-E's registered wall at x=2).
      v3 registers L-I walls {−1, −1/2, 0, 1/2}; the −1 event
      also hosts conc certs (z₁ = x₁+x₂ through (2,−2),(−2,2)).

  (ii) L-G GRID ENDPOINT DEFECT: the wall −2 is the START point
      of the v2 grid fine(−2,2,32), so it gets 1 bracket instead
      of 2 (brackets=3 vs expected 4; nothing unmatched or
      missing). Harness defect, same class as v1's L-E endpoint.
      v3 grid: fine(−3, 2, 40) (−2 interior).

  (iii) concurrent() MIRROR BUG (code): the Cramer solve had both
      signs negated, computing the ANTIPODE of the true pairwise
      intersection and checking the third form there. Effects,
      machine-probed: for zero-bias third forms the cert fires at
      the same locus with the same label (k(−p) = −k(p)), so those
      certs were exact; for biased third forms the labels/loci
      were mirror-swapped within box-symmetric families (every
      predicted P2 locus was still found — predicted-missing=[]
      on all 8 lines); and the bug created SPURIOUS families:
      (bx1n,bx1p,k) — two PARALLEL lines, never truly concurrent
      — fired everywhere except where det(k,bx1n) = 0, producing
      the fake L-C "events" at ν = ±1 (probe-verified: the 16
      certs dying at ν=−1 are exactly the (bx1n,bx1p,z0/z1)
      family across 8 masks). Wall types, P1, brackets, and the
      self-check were unaffected (spurious families persisted
      across walls; only their det=0 death loci leaked into P2).
      v3 fixes the Cramer signs: x = (g₁h₂−g₂h₁)/det,
      y = (g₂h₀−g₀h₂)/det.

Also resolved by hand (run-2 corrections accepted): L-E wall 2
types are {term} only (my hand "pair" persists across the wall:
λ = ν₂ stays in the same squeezing-qualifier class on both
sides); L-F wall −1 types are {conc, term} (conc from z₁ = x₁+x₂
through (2,−2)/(−2,2) at ν₂=−1; the (0,1)-mask z₁∝z₂ pair
persists). L-C/L-D wall-0 stay {pair, zero, term}: the candidate
conc triples (u₀, bx·, z₀) degenerate at the bloom into the
proportional pair z₀ ∝ u₀ and are correctly excluded.

MODEL (unchanged from v2, machine-verified): bit-masking at both
levels; parent list G_s = {(u_i, σ_i)} ∪ BOX; path list adds
{(ż_j^s, τ_j)}; terminal T_{s,t} = Σ_{j: t_j=1} out_j·ż_j^s +
b_out; term certificates = FD merge groups by EXACT T equality;
self-check vs machinery partition (hard).

CHECKS (unchanged): hard = bracket/wall-sets, P1 non-persisting
certs at every wall, shadows (non-persisting + class-constant),
self-check; soft = type ⊇-checks and P2-exception predictions
(mismatches are recorded corrections/data, not failures).

V3 PREDICTIONS (registered BEFORE run-3):
  L-P probe c-line: walls {−4,−2,0,2,4}, all conc. P2: none.
  L-B U1 δ₁-line ν=3/2: walls {−4,4,6} conc; shadow −6 (conc);
    P2 exception at 0 (u₀'s line through (2,−2),(−2,2));
    expected EXTRA P2 data at −6 (shadow leakage).
  L-C U5 ν-line δ₁=−1: wall {0}: {pair, zero, term}; P2
    exceptions at ±¼ (z₀=z₁ corner events at (2,−2)/(−2,2)).
  L-D U3 dupe-line: wall {0}: {pair, zero, term}; P2 at ±½.
  L-E U3 off-diagonal, grid [−2,3]: walls {0,1,2}: 0,1
    {pair,zero,term}; 2 {term}; SHADOW at ½ {pair} (the
    off-diagonal dupe; registered class-constant, exp-022 F-3);
    P2 at {−3/2,−1/2,1/2,3/2,5/2}; expected EXTRA P2 data at
    {3/8, 5/8} (leakage of the structural conc (z₀,z₁,u₀),
    which dies at the dupe point where z₀ ∥ z₁).
  L-F v3 sweep ν₁=1: walls {−1,0,1}: −1 {conc, term}; 0
    {pair,zero,term}; 1 {conc, pair, term}. P2: none.
  L-G v3 sweep ν₁=−1, grid [−3,2]: walls {−2, 0}: −2 {term};
    0 {pair,zero,term}; shadow −1 {pair}; P2 at {1}; expected
    EXTRA P2 data at {−9/8,−1,−7/8} (leakage of the structural
    concs (z₀,z₁,u₀/u₁), dying at the dupe shadow −1).
  L-I ν₁=1/2 line: walls {−1, −1/2, 0, 1/2}: −1 {term, conc};
    −1/2 {term}; 0 {pair,zero,term}; 1/2 {pair, term}; P2 at {1}.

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
    """Three nonzero pairwise-non-proportional forms, lines concurrent.
    v3: Cramer signs FIXED (v2 computed the antipode of g∩h)."""
    det = g[0] * h[1] - g[1] * h[0]
    if det == 0:
        return False  # parallel pair: no common point
    x = (g[1] * h[2] - g[2] * h[1]) / det
    y = (g[2] * h[0] - g[0] * h[2]) / det
    return k[0] * x + k[1] * y + k[2] == 0


def certificates(net):
    """(certs, key, selfcheck_ok) under the bit model (v2, verified)."""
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
          F(2): {"term"}}, {F(1, 2): {"pair"}},
         [F(-3, 2), F(-1, 2), F(1, 2), F(3, 2), F(5, 2)]),
        ("L-F v3 sweep nu1=1", lambda v: net_nodupe(1, v, 0),
         fine(F(-2), F(2), 32),
         {F(-1): {"conc", "term"}, F(0): {"pair", "zero", "term"},
          F(1): {"conc", "pair", "term"}}, {}, []),
        ("L-G v3 sweep nu1=-1", lambda v: net_nodupe(-1, v, 0),
         fine(F(-3), F(2), 40),
         {F(-2): {"term"}, F(0): {"pair", "zero", "term"}},
         {F(-1): {"pair"}}, [F(1)]),
        ("L-I nu1=1/2 line", lambda v: net_nodupe(F(1, 2), v, 0),
         fine(F(-2), F(2), 32),
         {F(-1): {"term", "conc"}, F(-1, 2): {"term"},
          F(0): {"pair", "zero", "term"}, F(1, 2): {"pair", "term"}},
         {}, [F(1)]),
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
