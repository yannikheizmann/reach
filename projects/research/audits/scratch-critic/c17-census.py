#!/usr/bin/env python3
"""C17 audit: recompute the exp-015 reader-sign census grouping over the
408-net grid independently (same e15.table_key(e15.structure(net)) as
run_exp017.py lines 291-294) and compare with results.json census."""

import importlib.util
import os
from collections import defaultdict

ROOT = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e13 = _load("run_exp013",
            os.path.join(ROOT, "experiments",
                         "exp-013-nu-family-phase-diagram",
                         "run_exp013.py"))
e15 = _load("run_exp015",
            os.path.join(ROOT, "experiments",
                         "exp-015-admissible-sign-census",
                         "run_exp015.py"))

grid = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
assert len(grid) == 408, len(grid)

groups = defaultdict(list)
for p in grid:
    st = e15.structure(e13.net_wnu(*p))
    groups[e15.table_key(st)].append(p)

print(f"[recompute] {len(groups)} distinct reader-sign census classes "
      f"over the grid")

recomputed = []
for key, members in groups.items():
    recomputed.append({
        "members": sorted(f"({w},{d},{nu})" for (w, d, nu) in members),
        "classes": sorted({e13.cell_of(*p) for p in members}),
    })

import json
with open(os.path.join(ROOT, "experiments",
                       "exp-017-tropical-sizes-probe",
                       "results", "results.json")) as f:
    stored = json.load(f)["census"]["groups"]

stored_part = sorted(frozenset(g["members"]) for g in stored)
recomp_part = sorted(frozenset(g["members"]) for g in recomputed)
print(f"[compare] stored groups={len(stored_part)} "
      f"recomputed groups={len(recomp_part)} "
      f"partition equal: {stored_part == recomp_part}")

cls_stored = sorted(tuple(sorted(g["classes"])) for g in stored)
cls_recomp = sorted(tuple(sorted(g["classes"])) for g in recomputed)
print(f"[compare] per-group phase classes equal: {cls_stored == cls_recomp}")
multi = [g["classes"] for g in stored if len(g["classes"]) != 1]
print(f"[scoping] census groups mixing phase classes: {multi if multi else 'none'}")

if stored_part != recomp_part:
    only_stored = set(stored_part) - set(recomp_part)
    only_recomp = set(recomp_part) - set(stored_part)
    print("  ONLY IN STORED:", [sorted(s)[:4] for s in only_stored])
    print("  ONLY IN RECOMP:", [sorted(s)[:4] for s in only_recomp])
