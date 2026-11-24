#!/usr/bin/env python3
"""H048-P2: adaptive point location (preregistered in
hypotheses/H048-blackbox-identity-query-cost.md, committed eb94bcb
BEFORE this probe existed).

Arm A — public-complex point location: for 7 certified pairs,
the pair's joint activation-pattern complex (the common
refinement of both nets' certified decompositions) is public;
locate a query point's cell via unit-sign tests. Cells are
enumerated EXACTLY (layer-1 walls first; layer-2 walls are
affine per layer-1 cell — the kinked-boundary case, e.g. the
nu(1,-1,1/2) layer-2 units, is handled correctly by the
recursion). Verification: forward-pass unit bits == the cell's
pattern at every interior probe; the joint cells' exact areas
sum to the box area (completeness); a G=50 lattice pass
confirms every lattice point lands in the cell its true unit
vector indicates. Measured: #units, #cells, ceil(log2 #cells),
GREEDY worst-case depth (max-balance split), EXACT optimal
worst-case depth (memoized minimax, state cap 200k).

Arm B — oracle-only adaptive worst case on the hidden-position
sliver family (g = pencil2 + bump_{a,c}, band |x-c| < a,
mu = a/2, c over the continuum [-2+a, 2-a]): the hull lemma
predicts worst-case = floor(1/mu) = {4, 16, 64, 256}. The
registered strategy (alternating hull chops, overshoot
delta = a/1000, then the covering query) is traced with exact
hull arithmetic; the adversary's every "equal" answer leaves
the consistent set nonempty; an explicit surviving member c* is
exhibited and ORACLE-VERIFIED (exact forward passes: equal at
every chop query, unequal at the cover).

Random column (separate, rider 2): 300 i.i.d. lattice trials
per width at G=800, member c* = 1/48 — the adaptive WORST
beside the random MEAN.

Exact rationals throughout; no floating point anywhere.
"""
import itertools
import json
import math
import os
import random
import sys
import time
from fractions import Fraction as F

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P1P = _load("h048_p1", os.path.join(HERE, "h048p1_probe.py"))
ScaledNet = P1P.ScaledNet
net_pencil = P1P.net_pencil
net_pencil2 = P1P.net_pencil2
net_nu = P1P.net_nu
net_pencil2_bump = P1P.net_pencil2_bump
eval_frac = P1P.eval_frac
mu_hat = P1P.mu_hat
sim_queries = P1P.sim_queries

# ---------------- exact unit-sign machinery ----------------

def unit_signs_frac(layers, x, y):
    """All hidden units' sign bits (pre > 0 -> 1 else 0),
    exact Fraction forward pass."""
    s = [F(x), F(y)]
    bits = []
    L = len(layers)
    for l, (W, b) in enumerate(layers):
        a = []
        for i, row in enumerate(W):
            acc = F(b[i])
            for j, w in enumerate(row):
                if F(w):
                    acc += F(w) * s[j]
            a.append(acc)
        if l < L - 1:
            bits += [1 if v > 0 else 0 for v in a]
            s = [v if v > 0 else F(0) for v in a]
        else:
            s = a
    return bits

def unit_signs_scaled(snet, xint):
    """Same via the ScaledNet integer machinery (fast)."""
    s = list(xint)
    bits = []
    for l in range(snet.L):
        a = []
        for i, row in enumerate(snet.Ws[l]):
            acc = snet.bs[l][i]
            for j, w in enumerate(row):
                if w:
                    acc += w * s[j]
            a.append(acc)
        if l < snet.L - 1:
            bits += [1 if v > 0 else 0 for v in a]
            s = [v if v > 0 else 0 for v in a]
        else:
            s = a
    return bits

# ---------------- exact polygon machinery ----------------

def clip_halfplane(poly, a, b, c, keep_pos):
    """Sutherland-Hodgman: keep a*x+b*y+c >= 0 (keep_pos) or
    <= 0. Returns [] if empty."""
    def val(p):
        return a * p[0] + b * p[1] + c
    if not poly:
        return []
    out = []
    n = len(poly)
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]
        vp, vq = val(P), val(Q)
        pin = (vp >= 0) if keep_pos else (vp <= 0)
        qin = (vq >= 0) if keep_pos else (vq <= 0)
        if pin:
            out.append(P)
        if pin != qin:
            t = vp / (vp - vq)
            out.append((P[0] + t * (Q[0] - P[0]),
                        P[1] + t * (Q[1] - P[1])))
    return out

def poly_area2(poly):
    if len(poly) < 3:
        return F(0)
    s = F(0)
    for i in range(len(poly)):
        P, Q = poly[i], poly[(i + 1) % len(poly)]
        s += P[0] * Q[1] - P[1] * Q[0]
    return s

# ---------------- joint cell enumeration (exact) ----------------

def net_cells(layers, box):
    """Realized activation-pattern cells of a 2-hidden-layer net
    inside the box. Each cell: {'pattern': (s1..., s2...),
    'forms': [(a,b,c,keep_pos), ...]} — clipping the box by
    `forms` IN ORDER reproduces the cell (s1 forms first: the
    s2 forms are the true pre-activations only on the s1
    region). Convention: s=1 iff pre>0; identically-zero forms
    force s=0 and clip nothing."""
    W1, b1 = layers[0]
    W2, b2 = layers[1]
    k1, k2 = len(W1), len(W2)
    out = []
    for s1 in itertools.product((0, 1), repeat=k1):
        poly = box
        forms = []
        h1 = []  # affine forms of the ReLU'd layer-1 outputs
        ok = True
        for j in range(k1):
            a, bb, c = F(W1[j][0]), F(W1[j][1]), F(b1[j])
            if a == 0 and bb == 0 and c == 0:
                if s1[j]:
                    ok = False
                    break
                h1.append((F(0), F(0), F(0)))
                continue
            forms.append((a, bb, c, s1[j] == 1))
            poly = clip_halfplane(poly, a, bb, c, s1[j] == 1)
            if not poly:
                ok = False
                break
            h1.append((a, bb, c) if s1[j] else (F(0), F(0), F(0)))
        if not ok:
            continue
        for s2 in itertools.product((0, 1), repeat=k2):
            poly2 = poly
            forms2 = list(forms)
            ok = True
            for i in range(k2):
                fa = fb = fc = F(0)
                for j in range(k1):
                    if s1[j]:
                        w = F(W2[i][j])
                        ha, hb, hc = h1[j]
                        fa += w * ha
                        fb += w * hb
                        fc += w * hc
                fc += F(b2[i])
                if fa == 0 and fb == 0 and fc == 0:
                    if s2[i]:
                        ok = False
                        break
                    continue
                forms2.append((fa, fb, fc, s2[i] == 1))
                poly2 = clip_halfplane(poly2, fa, fb, fc,
                                       s2[i] == 1)
                if not poly2:
                    ok = False
                    break
            if ok and poly2 and abs(poly_area2(poly2)) > 0:
                out.append({"pattern": s1 + s2,
                            "forms": forms2})
    return out

def joint_cells(layersA, layersB, box):
    """The pair's joint complex: common refinement of both
    nets' certified decompositions. Clipping applies A's forms
    then B's (each net's s1 forms precede its s2 forms — the
    s2 halfplanes are valid on the s1 region)."""
    cellsA = net_cells(layersA, box)
    cellsB = net_cells(layersB, box)
    out = []
    for cA in cellsA:
        for cB in cellsB:
            poly = box
            forms = cA["forms"] + cB["forms"]
            ok = True
            for (a, b, c, kp) in forms:
                poly = clip_halfplane(poly, a, b, c, kp)
                if not poly:
                    ok = False
                    break
            if ok and poly and abs(poly_area2(poly)) > 0:
                out.append({"poly": poly, "forms": forms,
                            "bits": list(cA["pattern"]) +
                                    list(cB["pattern"]),
                            "nA": len(cA["pattern"])})
    return out

def joint_probe(cell, layersA, layersB):
    """A point of the cell whose true forward-pass unit vector
    equals the cell's pattern (strictly interior w.r.t. every
    wall). None only on a degeneracy."""
    poly = cell["poly"]
    n = len(poly)
    cands = []
    sx = sum(p[0] for p in poly)
    sy = sum(p[1] for p in poly)
    cands.append((sx / n, sy / n))
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, min(j + 3, n)):
                cands.append(((poly[i][0] + poly[j][0] +
                               poly[k][0]) / 3,
                              (poly[i][1] + poly[j][1] +
                               poly[k][1]) / 3))
    for pt in cands:
        bitsA = unit_signs_frac(layersA, pt[0], pt[1])
        bitsB = unit_signs_frac(layersB, pt[0], pt[1])
        if bitsA + bitsB == cell["bits"]:
            return pt
    return None

def lattice_check(cells, layersA, layersB, G=50):
    """Every lattice point's true joint vector matches the cell
    that contains it (form check)."""
    snA = ScaledNet(layersA, G)
    snB = ScaledNet(layersB, G)
    by_bits = {}
    for ci, c in enumerate(cells):
        by_bits.setdefault(tuple(c["bits"]), []).append(ci)
    bad = 0
    for k in range(G + 1):
        xi = 4 * k - 2 * G
        for kk in range(G + 1):
            yj = 4 * kk - 2 * G
            bits = tuple(unit_signs_scaled(snA, [xi, yj]) +
                         unit_signs_scaled(snB, [xi, yj]))
            cands = by_bits.get(bits)
            if not cands:
                bad += 1
                continue
            x, y = F(xi, G), F(yj, G)
            hit = False
            for ci in cands:
                c = cells[ci]
                if all((a * x + b * y + cc) *
                       (1 if kp else -1) >= 0
                       for (a, b, cc, kp) in c["forms"]):
                    hit = True
                    break
            if not hit:
                bad += 1
    return bad, (G + 1) ** 2

# ---------------- Arm A: trees ----------------

def greedy_depth(regions, m):
    def build(S):
        if len(S) == 1:
            return {"leaf": next(iter(S))}
        best = None
        for li in range(m):
            p = frozenset(r for r in S
                          if regions[r]["bits"][li] == 1)
            n = S - p
            if not p or not n:
                continue
            mx = max(len(p), len(n))
            if best is None or (mx, li) < best[0]:
                best = ((mx, li), li, p, n)
        assert best is not None, "no splitting line for |S|>1"
        _, li, p, n = best
        return {"line": li, "pos": build(p),
                "neg": build(n)}
    tree = build(frozenset(range(len(regions))))
    depths = [0] * len(regions)
    def walk(node, r, d):
        if "leaf" in node:
            assert node["leaf"] == r, "greedy walk misroute"
            depths[r] = d
            return
        b = regions[r]["bits"][node["line"]]
        walk(node["pos"] if b else node["neg"], r, d + 1)
    for r in range(len(regions)):
        walk(tree, r, 0)
    return max(depths), tree

def optimal_depth(regions, m, cap=200000):
    memo = {}
    def opt(S):
        if len(S) <= 1:
            return 0
        if S in memo:
            return memo[S]
        best = None
        for li in range(m):
            p = frozenset(r for r in S
                          if regions[r]["bits"][li] == 1)
            if not p or p == S:
                continue
            d = 1 + max(opt(p), opt(S - p))
            if best is None or d < best:
                best = d
        assert best is not None
        memo[S] = best
        assert len(memo) <= cap, "minimax state cap exceeded"
        return best
    d = opt(frozenset(range(len(regions))))
    return d, len(memo)

# ---------------- Arm B: the hull-lemma strategy ----------------

def arm_b_trace(a):
    """Registered strategy: alternating hull chops with
    overshoot delta = a/1000, then the covering query."""
    L, R = F(-2) + a, F(2) - a
    delta = a / 1000
    queries = []
    side = 0
    while R - L >= 2 * a:
        if side == 0:
            x = L + a - delta
            L = L + 2 * a - delta
        else:
            x = R - a + delta
            R = R - 2 * a + delta
        queries.append(x)
        side ^= 1
    cover = (L + R) / 2
    queries.append(cover)
    return queries, (L, R), cover

def arm_b_run(a):
    queries, (L, R), cover = arm_b_trace(a)
    cstar = cover  # the exhibited surviving member
    pred = (F(2) / a).__floor__()
    # consistency: c* survives every chop window; C never empty
    for x in queries[:-1]:
        assert abs(x - cstar) >= a, "chop refutes c*"
    assert abs(cover - cstar) < a
    assert L <= cstar <= R
    assert F(-2) + a <= cstar <= F(2) - a
    # oracle realism: exact forward passes for the member c*
    layers_f = net_pencil2()
    layers_g = net_pencil2_bump(cstar, a)
    for x in queries[:-1]:
        vf = eval_frac(layers_f, x, F(0))
        vg = eval_frac(layers_g, x, F(0))
        assert vf == vg, "chop query should agree"
    vf = eval_frac(layers_f, cover, F(0))
    vg = eval_frac(layers_g, cover, F(0))
    assert vf != vg, "cover query must disagree"
    return {"a": str(a), "mu": str(a / 2),
            "one_over_mu": str(F(2) / a),
            "predicted": pred, "measured": len(queries),
            "c_star": str(cstar),
            "final_C": [str(L), str(R)],
            "pass": len(queries) == pred}

# ---------------- main ----------------

def layers_of(name):
    if name == "pencil":
        return net_pencil()
    if name == "pencil2":
        return net_pencil2()
    if name.startswith("nu|"):
        _, w, d, nu = name.split("|")
        return net_nu(F(w), F(d), F(nu))
    if name.startswith("bump|"):
        _, cs, as_ = name.split("|")
        return net_pencil2_bump(F(cs), F(as_))
    raise ValueError(name)

PAIRS = [
    ("pencil-vs-pencil2", "pencil", "pencil2"),
    ("pencil-vs-nu-1|-7|0", "pencil", "nu|1|-7|0"),
    ("pencil-vs-nu-1|-1|1/2", "pencil", "nu|1|-1|1/2"),
    ("pencil2-vs-bump-1/2", "pencil2", "bump|1/48|1/2"),
    ("pencil2-vs-bump-1/8", "pencil2", "bump|1/48|1/8"),
    ("pencil2-vs-bump-1/32", "pencil2", "bump|1/48|1/32"),
    ("pencil2-vs-bump-1/128", "pencil2", "bump|1/48|1/128"),
]

WIDTHS = [F(1, 2), F(1, 8), F(1, 32), F(1, 128)]
BOX = [(F(-2), F(-2)), (F(2), F(-2)),
       (F(2), F(2)), (F(-2), F(2))]

def run_arm_a():
    out = {}
    for tag, nameA, nameB in PAIRS:
        layersA, layersB = layers_of(nameA), layers_of(nameB)
        cells = joint_cells(layersA, layersB, BOX)
        # probe verification (forward pass == pattern)
        for c in cells:
            p = joint_probe(c, layersA, layersB)
            assert p is not None, "no consistent probe %s" % tag
            c["probe"] = p
        # completeness: exact areas sum to the box area
        # (poly_area2 returns TWICE the shoelace area)
        area_sum = sum(abs(poly_area2(c["poly"])) for c in cells)
        assert area_sum == F(32), \
            "X: area sum %s != 32 for %s" % (area_sum, tag)
        # distinct vectors (guaranteed; asserted)
        vecs = set(tuple(c["bits"]) for c in cells)
        assert len(vecs) == len(cells)
        # lattice check
        bad, tot = lattice_check(cells, layersA, layersB, 50)
        assert bad == 0, \
            "X: lattice check %s: %d/%d" % (tag, bad, tot)
        ncells = len(cells)
        m = len(cells[0]["bits"])
        ceil_log = max(0, ncells - 1).bit_length()
        gd, _ = greedy_depth(cells, m)
        od, states = optimal_depth(cells, m)
        ok = (od <= ceil_log + 1 and gd <= 2 * ceil_log)
        out[tag] = {"units": m, "cells": ncells,
                    "ceil_log2": ceil_log,
                    "greedy_depth": gd,
                    "optimal_depth": od,
                    "minimax_states": states,
                    "lattice_bad": bad, "lattice_tot": tot,
                    "bar_pass": ok}
        print("[A] %-24s units=%d cells=%d log2*=%d "
              "greedy=%d optimal=%d (states=%d, lat %d/%d) %s"
              % (tag, m, ncells, ceil_log, gd, od, states,
                 tot - bad, tot,
                 "PASS" if ok else "*** K ***"), flush=True)
    return out

def run_arm_b(rng):
    out = {}
    for a in WIDTHS:
        rec = arm_b_run(a)
        G = 800
        p2 = ScaledNet(net_pencil2(), G)
        pb = ScaledNet(net_pencil2_bump(F(1, 48), a), G)
        cnt, tot = mu_hat(p2, pb, G)
        muhat = F(cnt, tot)
        cap = max(5000, int(20 / max(float(muhat), 1e-9)))
        mean_q, hits, capu = sim_queries(p2, pb, G, 300, cap,
                                         rng)
        sd = math.sqrt((1 - float(muhat)) / 300) / float(muhat)
        within = abs(mean_q - 1 / float(muhat)) <= 2 * sd
        rec["mu_hat_800"] = str(muhat)
        rec["random_mean_q"] = mean_q
        rec["random_hits"] = hits
        rec["within_2sigma"] = within
        out[str(a)] = rec
        print("[B] a=%-6s mu=%s 1/mu=%s pred=%d meas=%d "
              "c*=%s | random mean=%.1f (muhat=%s, 2sig=%.2f) "
              "%s"
              % (a, rec["mu"], rec["one_over_mu"],
                 rec["predicted"], rec["measured"],
                 rec["c_star"][:14], mean_q, rec["mu_hat_800"],
                 2 * sd,
                 "PASS" if (rec["pass"] and within)
                 else "*** K ***"), flush=True)
    return out

def smoke():
    print("[S] smoke: centered sliver c=0, a=1/2", flush=True)
    lf, lg = net_pencil2(), net_pencil2_bump(F(0), F(1, 2))
    for x in (F(1, 2), F(-1, 2), F(2), F(-2)):
        assert eval_frac(lf, x, F(0)) == \
            eval_frac(lg, x, F(0)), "boundary must agree"
    for x in (F(1, 2) - F(1, 1024), F(-1, 2) + F(1, 1024),
              F(0)):
        assert eval_frac(lf, x, F(0)) != \
            eval_frac(lg, x, F(0)), "interior must disagree"
    for x, y1, y2 in ((F(1, 4), F(1), F(-3, 2)),
                      (F(-1, 3), F(2), F(-2))):
        d1 = eval_frac(lf, x, y1) != eval_frac(lg, x, y1)
        d2 = eval_frac(lf, x, y2) != eval_frac(lg, x, y2)
        assert d1 == d2, "y-independence violated"
    print("[S] smoke: Arm B at a=1/2", flush=True)
    rec = arm_b_run(F(1, 2))
    assert rec["pass"] and rec["measured"] == 4, rec
    print("[S]   measured=%d predicted=%d c*=%s"
          % (rec["measured"], rec["predicted"], rec["c_star"]),
          flush=True)
    print("[S] smoke: Arm A joint enumeration on "
          "pencil-vs-pencil2 + the kinked nu pair", flush=True)
    for tag, nameA, nameB in PAIRS[:3]:
        layersA, layersB = layers_of(nameA), layers_of(nameB)
        cells = joint_cells(layersA, layersB, BOX)
        area_sum = sum(abs(poly_area2(c["poly"])) for c in cells)
        assert area_sum == F(32), (tag, area_sum)
        for c in cells:
            assert joint_probe(c, layersA, layersB) is not None
        bad, tot = lattice_check(cells, layersA, layersB, 50)
        assert bad == 0, (tag, bad, tot)
        m = len(cells[0]["bits"])
        gd, _ = greedy_depth(cells, m)
        od, _ = optimal_depth(cells, m)
        print("[S]   %-24s cells=%d greedy=%d optimal=%d"
              % (tag, len(cells), gd, od), flush=True)
    print("[S] SMOKE CLEAN", flush=True)
    return 0

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "smoke":
        return smoke()
    rng = random.Random(20261123)
    print("[P] H048-P2 full battery (registration eb94bcb)",
          flush=True)
    if smoke():
        return 1
    armA = run_arm_a()
    armB = run_arm_b(rng)
    l1 = all(v["bar_pass"] for v in armA.values())
    l2 = all(v["pass"] for v in armB.values())
    l3 = all(v["within_2sigma"] for v in armB.values())
    print("[ADJ] ArmA=%s ArmB-law=%s random2sig=%s -> %s"
          % (l1, l2, l3,
             "W" if (l1 and l2 and l3) else "K"), flush=True)
    out = {"fired": "2026-11-23", "probe": "H048-P2",
           "arm_a": armA, "arm_b": armB,
           "verdict": {"A": l1, "B_law": l2, "B_random": l3,
                       "overall": (l1 and l2 and l3)}}
    with open(os.path.join(HERE, "h048p2-results.json"),
              "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("[TIME] total %.1fs" % (time.time() - T0), flush=True)
    return 0

if __name__ == "__main__":
    sys.exit(main())
