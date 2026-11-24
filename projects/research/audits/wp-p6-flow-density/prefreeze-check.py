#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""prefreeze-check.py — WP-P6 PRE-FREEZE VERIFICATION (NOT the registered
run; corpus statistics only, run BEFORE skeleton freeze, committed for
provenance — the WP-P1 pre-freeze discipline). Rebuilds the frozen corpus
via the adjudicated WP-H loader (imported, never re-transcribed) and
measures the declared-model quantities the skeleton must freeze:
mu/sigma grids, support/escape feasibility, cross-seed constant-coordinate
fractions, model-cost arithmetic, and the predicted structural kill.
Floats appear here ONLY in fit heuristics/predictions (declared); the
registered executor will be exact-only in value paths."""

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
assert not WPH.FAILS, f"WP-H loader controls failed: {WPH.FAILS}"
print("corpus rebuilt; WP-H loader controls P1-P4: "
      f"{WPH.N_CHECKS[0]} checks, {len(WPH.FAILS)} fails")

SWEEP = [1, 2, 3, 4, 5, 6, 7, 8]
NONCONST = ["pwl3-a0-s0", "pwl3-a0-s1", "pwl3-a0-s2", "pwl3-a2-s0",
            "pwl3-a2-s2", "xor4-a0-s0", "xor4-a0-s1", "xor4-a0-s2",
            "xor4-a1-s0", "xor4-a1-s2", "xor4-a2-s1", "fold-a0-s0",
            "fold-a0-s1", "fold-a0-s2", "fold-a1-s0", "fold-a1-s2",
            "fold-a2-s0", "fold-a2-s2", "bump-a0-s1", "bump-a1-s0",
            "bump-a1-s1", "bump-a2-s1"]
assert len(NONCONST) == 22 and set(NONCONST) <= set(trained)


def flat(layers):
    out = []
    for (W, b) in layers:
        for row in W:
            out.extend(row)
        out.extend(b)
    return out


def q(v, g):  # census tie rule on the 1/g grid, exact Fractions
    t = F(v) * g + F(1, 2)
    return F(t.__floor__(), g) if t.denominator != 1 else F(int(t), g)


cells = {}
for tag, rec in trained.items():
    task, arch = tag.rsplit("-a", 1)[0], int(tag.split("-a")[1][0])
    cells.setdefault((task, arch), []).append(flat(rec["net"].layers))

stats = {"max_abs_w": F(0), "max_abs_muhat": F(0), "max_sig": F(0),
         "max_dev_mu": F(0), "max_dev_qb_mu": F(0)}
per_arch = {}
n_const_coords = 0
n_coords = 0
per_cell_sigma_floor = {}
for (task, arch), vecs in sorted(cells.items()):
    np_ = len(vecs[0])
    n_coords += np_
    floor_ct = 0
    for i in range(np_):
        col = [v[i] for v in vecs]
        mu = sum(col, F(0)) / 3
        muhat = q(mu, 256)
        var = sum(((c - mu) ** 2 for c in col), F(0)) / 3
        sig_f = math.sqrt(float(var))
        sighat = max(q(F(sig_f).limit_denominator(10**12), 256), F(1, 256))
        if sighat == F(1, 256):
            floor_ct += 1
        if len(set(col)) == 1:
            n_const_coords += 1
        for c in col:
            stats["max_abs_w"] = max(stats["max_abs_w"], abs(c))
            stats["max_abs_muhat"] = max(stats["max_abs_muhat"], abs(muhat))
            stats["max_sig"] = max(stats["max_sig"], sighat)
            stats["max_dev_mu"] = max(stats["max_dev_mu"], abs(c - muhat))
            for b in SWEEP:
                qb = WPH.q_b(c, b)
                stats["max_dev_qb_mu"] = max(stats["max_dev_qb_mu"],
                                             abs(qb - muhat))
    per_cell_sigma_floor[f"{task}-a{arch}"] = floor_ct
    per_arch.setdefault(arch, []).append(floor_ct)

M = int(stats["max_abs_muhat"] * 256)
S = int(stats["max_sig"] * 256)
bits_mu = math.ceil(math.log2(2 * M + 1))
bits_sig = math.ceil(math.log2(S))
print()
print("=== corpus stats (pre-freeze) ===")
print(f"max |w| (trained)          : {stats['max_abs_w']} "
      f"= {float(stats['max_abs_w']):.4f}")
print(f"max |mu_hat| (1/256 grid)  : {M}/256  -> bits_mu = {bits_mu}")
print(f"max sigma_hat (1/256 grid)  : {S}/256 -> bits_sig = {bits_sig}")
print(f"max |w - mu_hat|           : {stats['max_dev_mu']} "
      f"= {float(stats['max_dev_mu']):.4f}")
print(f"max_b |q_b(w) - mu_hat|     : {stats['max_dev_qb_mu']} "
      f"= {float(stats['max_dev_qb_mu']):.4f}")
print(f"cross-seed EXACT-constant coords: {n_const_coords}/{n_coords} "
      f"({100*n_const_coords/n_coords:.1f}%)")
print(f"sigma-floor (1/256) coords per cell: "
      f"min {min(per_cell_sigma_floor.values())} "
      f"max {max(per_cell_sigma_floor.values())} of np per arch")

print()
print("=== model-cost arithmetic (frozen grids) ===")
for arch, np_ in ((0, 19), (1, 20), (2, 25)):
    C = np_ * (bits_mu + bits_sig)
    share_bits = F(C, 3)
    print(f"arch a{arch}: #p={np_}  C_cell={C} bits "
          f"({C/8:.1f} B)  share K=3: {share_bits} bits "
          f"= {float(share_bits)/8:.2f} B -> ceil {math.ceil(share_bits/8)} B"
          f" | K=12 share: {math.ceil(C/12/8)} B")

print()
print("=== predicted structural kill vs row zero (share alone) ===")
kill = 0
rows = []
for tag in NONCONST:
    arch = int(tag.split("-a")[1][0])
    np_ = {0: 19, 1: 20, 2: 25}[arch]
    C = np_ * (bits_mu + bits_sig)
    share_B = math.ceil(C / 3 / 8)
    rzb = rz["trained"][tag]["bytes_star_1_16"]
    if share_B >= rzb:
        kill += 1
    rows.append((tag, rzb, share_B))
print(f"model-share(K=3) >= rz bytes*(1/16) on {kill}/22 nonconstant")
for t, r, s in rows:
    print(f"  {t:14s} rz={r:2d}  share={s:2d}")

print()
print("=== heuristic code-length prediction (float estimate, NOT scored) ===")
# bits/coord ~= -log2( phi(0) * (1/256) / sigma_hat ) for spread coords,
# 1.386 bits for sigma-floor coords; b-dependence: width (1/256)->bin of
# the QUANTIZED value has width 2^-b in w-units at b<=8... coded datum is
# the 1/256-bin containing q_b(w): mass ~ binwidth_w = 1/256 always.
for arch, np_ in ((0, 19), (1, 20), (2, 25)):
    tot_const = sum(per_arch[arch])
    ncells = len(per_arch[arch])
    print(f"a{arch}: per-arch constant-ish coords {tot_const}/{ncells*np_}")

print()
print("=== feasibility of row-zero byte references ===")
print("frozen bytes_star_1_16 present on all 22:",
      all(rz["trained"][t]["bytes_star_1_16"] is not None
          for t in NONCONST))
