#!/usr/bin/env python3
"""L63 independent re-run of the exp-026 KEY-2 census (machinery imported
VERBATIM via run_fb1b.py, which imports exp-017 tropics.py + exp-013 grid).
Writes ONLY to audits/scratch-l63/. Nothing in the frozen experiment is
modified.

For each of the 408 grid points: recompute KEY 2 at the point and at the six
eps-perturbations, record
  - jumped directions (canonical KEY-2 comparison, implemented independently
    here as a comparison of the fine-grained part tuples),
  - per-direction diffs at FINER grain than fb1b's `mech`:
      parent(s).survP / survQ / cells_P / cells_Q / presence
      small.P_B small.Q_B small.ref_B small.f_B
      big.P_B   big.Q_B   big.ref_B   big.f_B
      M (certified box scale -- continuous datum, kept separate)
Output: audits/scratch-l63/l63-rerun.json
"""
import json
import os
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/yannikheizmann/github/research"


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fb = _load("run_fb1b", os.path.join(
    ROOT, "experiments", "exp-026-wall-corner-locus-equality", "run_fb1b.py"))
e13 = fb.e13
EPS = fb.EPS

# independent canonical form: fine-grained named parts only
def fine_parts(k):
    out = {}
    for s, v in sorted(k["per"].items()):
        out[f"p{s}.survP"] = v["survP"]
        out[f"p{s}.survQ"] = v["survQ"]
        out[f"p{s}.cells_P"] = v["cells"][0]
        out[f"p{s}.cells_Q"] = v["cells"][1]
    sg = k["small_glob"]
    out["small.P_B"], out["small.Q_B"] = sg[0], sg[1]
    out["small.ref_B"], out["small.f_B"] = sg[2], sg[3]
    bg = k["big_glob"]
    out["big.P_B"], out["big.Q_B"] = bg[0], bg[1]
    out["big.ref_B"], out["big.f_B"] = bg[2], bg[3]
    return out


def fine_diff(k0, k1):
    a, b = fine_parts(k0), fine_parts(k1)
    out = []
    for name in sorted(set(a) | set(b)):
        if name not in a or name not in b:
            out.append(name + "!presence")
        elif a[name] != b[name]:
            out.append(name)
    return out


def main():
    t0 = time.time()
    grid = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
    assert len(grid) == 408
    res = {}
    for n, p in enumerate(grid):
        w, d, nu = p
        k0 = fb.key_at(w, d, nu)
        f0 = fine_parts(k0)
        dirs = {}
        for idx, sgn in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)):
            q = list(map(F, p))
            q[idx] += sgn * EPS
            kq = fb.key_at(*q)
            dirs[f"{'wdn'[idx]}{'+' if sgn > 0 else '-'}"] = fine_diff(k0, kq)
        jumped = [dn for dn, df in dirs.items() if df]
        res[str(tuple(map(F, p)))] = {
            "jump": bool(jumped),
            "jump_dirs": jumped,
            "diffs": dirs,
        }
        if (n + 1) % 51 == 0:
            print(f"... {n+1}/408 ({time.time()-t0:.0f}s)", flush=True)
    with open(os.path.join(HERE, "l63-rerun.json"), "w") as fh:
        json.dump(res, fh, indent=0, default=str)
    njump = sum(1 for v in res.values() if v["jump"])
    print(f"done: 408 points, W_trop(recomputed) = {njump}, "
          f"{time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
