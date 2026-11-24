#!/usr/bin/env python3
"""H019 part-(c) TRIPLE-POINT CENSUS (orchestrator, first-hand,
seconds) — resolves the candidate's own flagged live tension.

The tension (hypotheses/H019-flat-expansion-spline-normal-form.md,
"Expected failure cases", frozen at seed): L1 says simple
arrangements are universally hinge (constant per-wall jumps), yet
exp-041 measured universal piece-merge (28/28 nets; zero-jump
subsegments ON functional walls). By L1, a zero-jump subsegment on a
functional wall is IMPOSSIBLE on a simple arrangement (a hinge's
jump is constant along its whole line). So either the cohort's
functional wall arrangements are NON-SIMPLE (in-box flats exist —
plausible: the F(-2..2) grid makes concurrent lines common), or L1
is refuted.

PRE-COMMITTED VERDICT RULE (frozen by the H019 record's own
"Cheapest falsifiable test" part (c): "if simple nets show
piece-merge, KILL"):
- KILL: any net with piece-merge evidence (a functional wall with
  >= 1 zero-jump subsegment AND >= 1 nonzero-jump subsegment) whose
  FUNCTIONAL wall lines have NO in-box flat (no point where >= 3
  concur, within the census box).
- CORROBORATE: every piece-merge net has >= 1 in-box flat among
  functional walls.

Data: the frozen exp-041 per-net results JSONs (28 nets; ground.
walls[].line = exact (a,b,c) strings; per-wall n_subseg /
n_zero_jump_subseg; census box [-4,4]^2 per run_fg2 BOXLO/BOXHI).
The 28-net biased cohort is CERTIFIED CLEAN (premise-recheck
adjudication a3c5169: 0/28 coincidence configs; W1 = I makes
level-1 coincidences impossible), so the stored wall data is
trustworthy.
"""
import glob
import json
import os
import re
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
RES_DIR = os.path.join(R, "experiments", "exp-041-fg2-jumpvector-skeleton")
M = F(4)


def flats_of(lines):
    """Exact concurrence classes with k >= 3 lines, in-box."""
    n = len(lines)
    pts = {}
    for i in range(n):
        for j in range(i + 1, n):
            (a1, b1, c1), (a2, b2, c2) = lines[i], lines[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            x = ((-c1) * b2 - b1 * (-c2)) / det
            y = (a1 * (-c2) - (-c1) * a2) / det
            if abs(x) > M or abs(y) > M:
                continue
            ks = [k for k in range(n)
                  if lines[k][0] * x + lines[k][1] * y
                  + lines[k][2] == 0]
            if len(ks) >= 3:
                pts.setdefault((x, y), set()).update(ks)
    # merge: distinct pair-points may be the same flat (dedup by
    # coordinates; keep max k)
    out = {}
    for (x, y), ks in pts.items():
        out[(x, y)] = max(out.get((x, y), 0), len(ks))
    return out


def main():
    files = sorted(glob.glob(os.path.join(RES_DIR, "results-net*.json")),
                   key=lambda p: int(re.findall(
                       r"results-net(\d+)\.json",
                       os.path.basename(p))[0]))
    assert len(files) == 28, f"expected 28 nets, got {len(files)}"
    kill_nets = []
    rows = []
    n_pm_nets = 0
    n_flat_nets = 0
    for path in files:
        r = json.load(open(path))
        tag = f"net{r['net']:2d}"
        func, pm_walls, all_lines, n_offbox = [], 0, [], 0
        for w in r["ground"]["walls"]:
            ln = (F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
            if not w.get("on_box"):
                n_offbox += 1
                continue     # no in-box extent: cannot host or form
                             # an in-box flat (its line misses the box)
            all_lines.append(ln)
            if w["functional"]:
                func.append(ln)
                if w["n_zero_jump_subseg"] >= 1:
                    pm_walls += 1     # piece-merge evidence
        fl_func = flats_of(func)
        fl_all = flats_of(all_lines)
        if pm_walls:
            n_pm_nets += 1
        if fl_func:
            n_flat_nets += 1
        rows.append((tag, len(all_lines), len(func), pm_walls,
                     len(fl_func),
                     sorted(fl_func.values(), reverse=True),
                     len(fl_all)))
        if pm_walls and not fl_func:
            kill_nets.append(tag)

    print(f"{'net':8s} {'walls':>5s} {'func':>4s} {'pm-walls':>8s} "
          f"{'flats(func)':>11s} {'k-list':>12s} {'flats(all)':>10s}")
    for row in rows:
        print(f"{row[0]:8s} {row[1]:5d} {row[2]:4d} {row[3]:8d} "
              f"{row[4]:11d} {str(row[5]):>12s} {row[6]:10d}")
    print()
    print(f"piece-merge nets: {n_pm_nets}/28 (exp-041 measured 28/28 "
          f"nets with piece-merge)")
    print(f"flat-rich (>=1 in-box flat among FUNCTIONAL walls): "
          f"{n_flat_nets}/28")
    print()
    if kill_nets:
        print(f"CENSUS VERDICT: KILL — piece-merge on simple "
              f"arrangements: {kill_nets} — H019's L1 is REFUTED at "
              f"seed by its own pre-committed falsifier")
        raise SystemExit(1)
    if n_pm_nets > 0 and n_flat_nets == n_pm_nets:
        print("CENSUS VERDICT: CORROBORATED — every piece-merge net "
              "has >= 1 in-box flat among its functional walls; the "
              "L1-vs-exp-041 tension resolves IN FAVOR of H019 "
              "(piece-merge is flat-localized on this cohort)")
    else:
        print(f"CENSUS VERDICT: MIXED — {n_flat_nets} flat-rich vs "
              f"{n_pm_nets} piece-merge nets; adjudicate per-net "
              "before any conclusion")


if __name__ == "__main__":
    main()
