#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""heuristic-prediction.py — WP-P6 float64 heuristic ONLY (inputs the
skeleton's honest self-prediction; nothing here is scored — the
registered executor is exact-only in value paths). Estimates per-net
D1 bytes: code lengths under the cell diagonal Gaussian (fit includes
the target — steelman), model share C/3, best feasible b from the
frozen row-zero certified errors."""

import json
import math
import os
import sys
from fractions import Fraction

F = Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
import importlib.util
sys.path.insert(0, os.path.join(ROOT, "audits", "wp-harness-protocol"))
spec = importlib.util.spec_from_file_location(
    "wph", os.path.join(ROOT, "audits", "wp-harness-protocol",
                        "executor.py"))
WPH = importlib.util.module_from_spec(spec)
spec.loader.exec_module(WPH)

rz = json.load(open(os.path.join(
    ROOT, "audits", "wp-harness-protocol", "results-wph.json")))
frozen, trained, random = WPH.rebuild_corpus()
WPH.loader_controls(frozen, trained, random)
assert not WPH.FAILS

NONCONST = ["pwl3-a0-s0", "pwl3-a0-s1", "pwl3-a0-s2", "pwl3-a2-s0",
            "pwl3-a2-s2", "xor4-a0-s0", "xor4-a0-s1", "xor4-a0-s2",
            "xor4-a1-s0", "xor4-a1-s2", "xor4-a2-s1", "fold-a0-s0",
            "fold-a0-s1", "fold-a0-s2", "fold-a1-s0", "fold-a1-s2",
            "fold-a2-s0", "fold-a2-s2", "bump-a0-s1", "bump-a1-s0",
            "bump-a1-s1", "bump-a2-s1"]
SWEEP = [1, 2, 3, 4, 5, 6, 7, 8]
BITS_MU, BITS_SIG = 13, 12
SQ2PI = math.sqrt(2 * math.pi)


def flat(layers):
    out = []
    for (W, b) in layers:
        for row in W:
            out.extend(row)
        out.extend(b)
    return out


def phi(t):
    return math.exp(-t * t / 2) / SQ2PI


cells = {}
for tag, rec in trained.items():
    task, arch = tag.rsplit("-a", 1)[0], int(tag.split("-a")[1][0])
    cells.setdefault((task, arch), []).append(flat(rec["net"].layers))

fit = {}
for (task, arch), vecs in cells.items():
    ms = []
    for i in range(len(vecs[0])):
        col = [v[i] for v in vecs]
        mu = sum(col, F(0)) / 3
        var = sum(((c - mu) ** 2 for c in col), F(0)) / 3
        sig = max(math.sqrt(float(var)), 1 / 256)
        ms.append((float(mu), sig))
    fit[(task, arch)] = ms

print("net            rz  best_b  code_b  share_b  pred_B  ratio")
ratios = []
for tag in NONCONST:
    task, arch = tag.rsplit("-a", 1)[0], int(tag.split("-a")[1][0])
    ms = fit[(task, arch)]
    np_ = len(ms)
    share_bits = np_ * (BITS_MU + BITS_SIG) / 3
    rzb = rz["trained"][tag]["bytes_star_1_16"]
    best = None
    for b in SWEEP:
        err = F(rz["trained"][tag]["curve"][b]["err"])
        if err > F(1, 16):
            continue
        ql = WPH.quantize_layers(trained[tag]["net"].layers, b)
        vec = flat(ql)
        code_bits = 0.0
        for i, w in enumerate(vec):
            mu, sig = ms[i]
            half = 0.5 ** (b + 1)   # bins at the 2^b grid (declared)
            lo = (float(w) - half - mu) / sig
            hi = (float(w) + half - mu) / sig
            mass = 0.5 * (math.erf(hi / math.sqrt(2))
                          - math.erf(lo / math.sqrt(2)))
            code_bits += -math.log2(mass)
        tot = share_bits + code_bits
        B = math.ceil(tot / 8)
        code_B = math.ceil(code_bits / 8)
        if best is None or B < best[0]:
            best = (B, b, code_B)
    pred_B, best_b, code_B = best
    ratios.append(pred_B / rzb)
    print(f"{tag:14s} {rzb:2d}   {best_b}     {code_B:2d}     "
          f"{math.ceil(share_bits/8):2d}      {pred_B:2d}    "
          f"{pred_B/rzb:.2f}")
ratios.sort()
print(f"\nmedian ratio {ratios[10]:.2f}  (min {ratios[0]:.2f} "
      f"max {ratios[-1]:.2f})")
nkill = sum(1 for r in ratios if r >= 3)
print(f"ratio >= 3 on {nkill}/22")
# steelman: model cost EXCLUDED (free model)
print("\nfree-model steelman (code bytes alone vs rz):")
fk = 0
for tag in NONCONST:
    task, arch = tag.rsplit("-a", 1)[0], int(tag.split("-a")[1][0])
    ms = fit[(task, arch)]
    rzb = rz["trained"][tag]["bytes_star_1_16"]
    best = None
    for b in SWEEP:
        err = F(rz["trained"][tag]["curve"][b]["err"])
        if err > F(1, 16):
            continue
        ql = WPH.quantize_layers(trained[tag]["net"].layers, b)
        vec = flat(ql)
        code_bits = 0.0
        for i, w in enumerate(vec):
            mu, sig = ms[i]
            half = 0.5 ** (b + 1)   # bins at the 2^b grid (declared)
            lo = (float(w) - half - mu) / sig
            hi = (float(w) + half - mu) / sig
            mass = 0.5 * (math.erf(hi / math.sqrt(2))
                          - math.erf(lo / math.sqrt(2)))
            code_bits += -math.log2(mass)
        B = math.ceil(code_bits / 8)
        if best is None or B < best:
            best = B
    if best >= rzb:
        fk += 1
print(f"code-alone bytes >= rz bytes on {fk}/22")
