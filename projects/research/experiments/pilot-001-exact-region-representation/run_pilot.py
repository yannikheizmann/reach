#!/usr/bin/env python3
"""Pilot-001: exact activation-pattern (polyhedral) representation of tiny
2-input ReLU networks. Pure Python stdlib; all arithmetic in Fractions
(exact rationals) — no tolerances anywhere. See README.md in this directory
for the pre-registered question, criteria, method, and limitations."""

from __future__ import annotations

import json
import math
import platform
import random
import sys
import time
from fractions import Fraction
from itertools import combinations, product

BOX = (Fraction(-2), Fraction(2))


# ---------------------------------------------------------------- network --

class Net:
    """sizes = [d_in, h1, ..., hk, d_out]; ReLU on all but last layer."""

    def __init__(self, sizes, layers=None):
        self.sizes = sizes
        self.layers = layers  # list of (W, b); W: list of rows (lists)

    @classmethod
    def random(cls, sizes, seed, scale_w=0.8, scale_b=0.5):
        rng = random.Random(seed)
        layers = []
        for i in range(len(sizes) - 1):
            W = [[Fraction(rng.gauss(0.0, scale_w)) for _ in range(sizes[i])]
                 for _ in range(sizes[i + 1])]
            b = [Fraction(rng.gauss(0.0, scale_b)) for _ in range(sizes[i + 1])]
            layers.append((W, b))
        return cls(sizes, layers)

    @property
    def m(self):  # number of hidden units
        return sum(self.sizes[l] for l in range(1, len(self.sizes) - 1))

    def units(self):
        out = []
        for l in range(len(self.layers) - 1):
            for j in range(self.sizes[l + 1]):
                out.append((l, j))
        return out


def forward(net, x):
    """Exact forward pass. x: tuple/list of Fractions. Returns (output, pres)."""
    z = list(x)
    pres = []
    L = len(net.layers)
    for l, (W, b) in enumerate(net.layers):
        a = [sum(W[j][i] * z[i] for i in range(len(z))) + b[j]
             for j in range(len(W))]
        if l < L - 1:
            pres.append(a)
            z = [v if v > 0 else Fraction(0) for v in a]
        else:
            z = a
    return z, pres


# ------------------------------------------------ masked forms & regions --

def masked_forms(net, s):
    """Return (forms, (A, c)) under pattern s (dict unit->0/1).
    forms[(l,j)] = (w tuple, b Fraction): masked affine form g_{l,j} (D3).
    (A, c): output affine map with f(x) = A.x + c on P_s (D5). d_out = 1."""
    d = net.sizes[0]
    L = len(net.layers)
    forms = {}
    prev_masked = None
    for l in range(L - 1):
        W, b = net.layers[l]
        cur = []
        for j in range(len(W)):
            if l == 0:
                cur.append((tuple(W[j]), b[j]))
            else:
                w = [Fraction(0)] * d
                bb = b[j]
                for i, (wi, bi) in enumerate(prev_masked):
                    coef = W[j][i]
                    if coef != 0:
                        for k in range(d):
                            w[k] += coef * wi[k]
                        bb += coef * bi
                cur.append((tuple(w), bb))
        for j, item in enumerate(cur):
            forms[(l, j)] = item
        prev_masked = []
        for j, (w, bb) in enumerate(cur):
            sj = s[(l, j)]
            prev_masked.append((tuple(sj * wk for wk in w), sj * bb))
    W, b = net.layers[L - 1]
    assert len(W) == 1, "pilot assumes scalar output"
    A = [Fraction(0)] * d
    c = b[0]
    for i, (wi, bi) in enumerate(prev_masked):
        coef = W[0][i]
        if coef != 0:
            A = [A[k] + coef * wi[k] for k in range(d)]
            c += coef * bi
    return forms, (A, c)


def pattern_constraints(net, forms, s):
    """Halfplanes a.x <= b defining P_s (pattern sign constraints only)."""
    cons = []
    for u in net.units():
        w, bb = forms[u]
        if s[u] == 1:      # g >= 0  <=>  -w.x <= +bb
            cons.append((tuple(-wk for wk in w), bb))
        else:              # g <= 0  <=>  w.x <= -bb
            cons.append((w, -bb))
    return cons


def box_constraints(d):
    cons = []
    for k in range(d):
        e = [Fraction(0)] * d
        e[k] = Fraction(1)
        cons.append((tuple(e), BOX[1]))
        cons.append((tuple(-x for x in e), -BOX[0]))
    return cons


def feasible2d(cons):
    """Exact nonemptiness of {x in R^2 : a.x <= b for all (a,b) in cons}.
    Pairwise-intersection lemma (see README): nonempty iff some pairwise
    intersection of constraint lines satisfies all constraints."""
    for a, bb in cons:
        if a[0] == 0 and a[1] == 0:
            if bb < 0:
                return False  # 0 <= b fails
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        ok = True
        for a, bb in cons:
            if a[0] * x + a[1] * y > bb:
                ok = False
                break
        if ok:
            return True
    return False


def build_representation(net):
    """Enumerate all patterns; keep feasible ones. Returns list of dicts."""
    units = net.units()
    d = net.sizes[0]
    assert d == 2, "pilot is d=2 only"
    bcons = box_constraints(d)
    regions = []
    for bits in product((0, 1), repeat=len(units)):
        s = dict(zip(units, bits))
        forms, (A, c) = masked_forms(net, s)
        cons = pattern_constraints(net, forms, s)
        if feasible2d(cons + bcons):
            regions.append({
                "pattern": bits,
                "map": (A, c),
                "cons": cons,
            })
    return regions, units


# ------------------------------------------------------------ evaluation --

def matches(region, x):
    """Exact membership test for P_s (box constraints not re-checked here:
    sample points are generated inside the box)."""
    for a, bb in region["cons"]:
        if a[0] * x[0] + a[1] * x[1] > bb:
            return False
    return True


def region_eval(region, x):
    A, c = region["map"]
    return A[0] * x[0] + A[1] * x[1] + c


# ---------------------------------------------------------------- metrics --

def storage_bytes(net, regions):
    """Honest accounting, self-contained evaluation data only.
    dense: parameters as float64 (8B each).
    region list: per region: all constraint halfplanes (m x (d+1) numbers)
    + affine map (d+1) numbers + pattern bits, all as float64."""
    d = net.sizes[0]
    dense_params = sum(len(W) * len(W[0]) + len(b) for W, b in net.layers)
    dense_bytes = dense_params * 8
    ncons = len(regions[0]["cons"]) if regions else 0
    per_region = (ncons * (d + 1) + (d + 1)) * 8 + (len(regions[0]["pattern"]) + 7) // 8
    region_bytes = len(regions) * per_region if regions else 0
    return {
        "dense_params": dense_params,
        "dense_bytes": dense_params * 8,
        "regions_count": len(regions),
        "region_list_bytes": region_bytes,
        "bytes_ratio_region_over_dense": (region_bytes / dense_bytes) if dense_bytes else None,
    }


def latency_micros(net, regions, points, reps=3):
    """Structural per-point latency (pure Python): dense forward vs
    naive region-scan lookup with early exit. Medians over reps."""
    def bench(fn):
        times = []
        for _ in range(reps):
            t0 = time.perf_counter()
            for x in points:
                fn(x)
            times.append((time.perf_counter() - t0) / len(points))
        return sorted(times)[len(times) // 2] * 1e6

    dense = bench(lambda x: forward(net, x))
    lookup = bench(lambda x: lookup_eval(net, regions, x))
    return {"dense_forward_us_per_point": dense,
            "region_scan_lookup_us_per_point": lookup}


def lookup_eval(net, regions, x):
    for r in regions:
        if matches(r, x):
            return region_eval(r, x)
    return None


# ------------------------------------------------------------------- run --

def degenerate_net():
    """Hand-built: duplicate rows (coincident lines), always-on unit (zero
    row, positive bias), always-off unit (zero row, negative bias)."""
    W1 = [[Fraction(1), Fraction(0)], [Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    b1 = [Fraction(0), Fraction(-1), Fraction(1)]
    W2 = [[Fraction(1), Fraction(1), Fraction(0)], [Fraction(-1), Fraction(0), Fraction(1)]]
    b2 = [Fraction(0), Fraction(1)]
    W3 = [[Fraction(1), Fraction(-1)]]
    b3 = [Fraction(0)]
    return Net([2, 3, 2, 1], [(W1, b1), (W2, b2), (W3, b3)])


def verify(net, regions, m):
    """S1 + S2 on grid + random exact points. Returns metrics dict."""
    d = net.sizes[0]
    n_grid = 101 if m <= 8 else (51 if m <= 10 else 41)
    n_rand = 2000 if m <= 8 else (1000 if m <= 10 else 500)
    pts = []
    step = (BOX[1] - BOX[0]) / (n_grid - 1)
    for i in range(n_grid):
        for j in range(n_grid):
            pts.append((BOX[0] + i * step, BOX[0] + j * step))
    rng = random.Random(12345)
    lo, hi = float(BOX[0]), float(BOX[1])
    for _ in range(n_rand):
        pts.append((Fraction(rng.uniform(lo, hi)), Fraction(rng.uniform(lo, hi))))

    uncovered = 0
    mismatches = 0
    multi = 0
    for x in pts:
        hit = 0
        for r in regions:
            if matches(r, x):
                hit += 1
                fx, _ = forward(net, x)
                if region_eval(r, x) != fx[0]:
                    mismatches += 1
        if hit == 0:
            uncovered += 1
        elif hit > 1:
            multi += 1
    return {
        "n_points": len(pts),
        "uncovered_points": uncovered,
        "value_mismatches": mismatches,
        "multi_region_points": multi,
    }


def unit_saturation(net, m):
    """Fraction of a coarse grid where each unit is active (diagnostic)."""
    pts = []
    n = 25
    step = (BOX[1] - BOX[0]) / (n - 1)
    for i in range(n):
        for j in range(n):
            pts.append((BOX[0] + i * step, BOX[0] + j * step))
    units = net.units()
    active = {u: 0 for u in units}
    for x in pts:
        _, pres = forward(net, x)
        for (l, j) in units:
            if pres[l][j] >= 0:
                active[(l, j)] += 1
    return {f"unit_{l}_{j}": active[(l, j)] / len(pts) for (l, j) in units}


def distinct_maps(regions):
    seen = set()
    for r in regions:
        A, c = r["map"]
        seen.add((tuple(A), c))
    return len(seen)


def run_config(name, net, seed, timed=True):
    m = net.m
    t0 = time.perf_counter()
    regions, units = build_representation(net)
    t_build = time.perf_counter() - t0
    res = {
        "config": name,
        "sizes": net.sizes,
        "seed": seed,
        "m_hidden_units": m,
        "patterns_total": 2 ** m,
        "patterns_feasible": len(regions),
        "feasible_fraction": len(regions) / (2 ** m),
        "distinct_affine_maps": distinct_maps(regions),
        "build_seconds": t_build,
        "saturation": unit_saturation(net, m),
    }
    res.update(verify(net, regions, m))
    res.update(storage_bytes(net, regions))
    if timed:
        pts = []
        rng = random.Random(999)
        lo, hi = float(BOX[0]), float(BOX[1])
        for _ in range(300):
            pts.append((Fraction(rng.uniform(lo, hi)), Fraction(rng.uniform(lo, hi))))
        res.update(latency_micros(net, regions, pts))
    return res


def main():
    results = {"env": {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "arithmetic": "fractions.Fraction (exact)",
        "box": "[str, str] rational endpoints [-2, 2]",
    }, "runs": []}
    for sizes, seeds in [([2, 3, 3, 1], [0, 1, 2]),
                         ([2, 4, 4, 1], [0, 1, 2]),
                         ([2, 5, 5, 1], [0]),
                         ([2, 6, 6, 1], [0])]:
        for seed in seeds:
            net = Net.random(sizes, seed)
            r = run_config(f"{sizes}-seed{seed}", net, seed)
            results["runs"].append(r)
            print(f"[done] {r['config']}: feasible {r['patterns_feasible']}/{r['patterns_total']}"
                  f" uncovered={r['uncovered_points']} mismatches={r['value_mismatches']}"
                  f" ratio={r['bytes_ratio_region_over_dense']}", flush=True)
    deg = degenerate_net()
    r = run_config("degenerate-hand-built", deg, None)
    results["runs"].append(r)
    print(f"[done] {r['config']}: feasible {r['patterns_feasible']}/{r['patterns_total']}"
          f" uncovered={r['uncovered_points']} mismatches={r['value_mismatches']}", flush=True)

    import os
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump(results, f, indent=1, default=str)
    print("[saved] results/results.json")


if __name__ == "__main__":
    main()
