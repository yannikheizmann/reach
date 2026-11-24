#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cost-probe-h044.py — SCRATCH pre-fire cost probe (never
staged; untracked). Validates the cohort path (b3 != 0,
AMENDMENT 1) on the two cheap cohort nets with FULL agreement,
and measures the SMT arm's cost on all three (the enumeration
side's cohort costs are already measured first-hand in P-M45:
0.1 / 37.8 / 208.4 s)."""

import importlib.util
import os
import sys
import time
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
sys.argv = [sys.argv[0]]  # scrub --smoke etc.

spec = importlib.util.spec_from_file_location(
    "pc44", os.path.join(
        ROOT, "audits", "h044-smt-proof-carrying-extraction",
        "executor.py"))
ex = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(ex)
except SystemExit:
    pass

nets, loader_ok = ex.load_universe()
print("loader_ok:", loader_ok, flush=True)

for tag, full in (("tr-bump-a0-s0", True),
                  ("tr-bump-a1-s0", True),
                  ("tr-bump-a2-s1", False)):
    net = nets[tag]
    b3 = F(net.layers[2][1][0])
    rec = {"tag": tag, "b3": str(b3)}
    t0 = time.process_time()
    smtc = ex.smt_extract(net)
    rec["t_SMT_s"] = round(time.process_time() - t0, 1)
    rec.update({k: smtc[k] for k in
                ("n_realized", "n_empty_proven", "n_cand_lines",
                 "n_cells_realized", "n_cell_queries",
                 "n_real_pattern_keys", "proof_total_chars")})
    if full:
        t0 = time.process_time()
        mach = ex.machinery_complex(net)
        rec["t_R_s"] = round(time.process_time() - t0, 1)
        rec["agree"] = (smtc["real_walls"] == mach["real_walls"]
                        and ex.serialize_complex(smtc)
                        == ex.serialize_complex(mach))
        rec["walls"] = [tuple(str(v) for v in w)
                        for w in smtc["real_walls"]]
    print(rec, flush=True)
print("PROBE DONE, cpu", round(time.process_time(), 1), flush=True)
