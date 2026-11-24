#!/usr/bin/env python3
"""H020 part-(a) ZERO-JUMP JOIN (orchestrator, first-hand, seconds):
for every zero-jump subsegment in the stored exp-041 per-subsegment
data (28-net biased cohort), perform the glue and verify d = 0
EXACTLY — a pure join against the frozen artifacts.

Mechanics (independent re-derivation, not a re-read of exp-041's
census): each net is reconstructed through the production path
(fc1.random_net(k), the pinned exp-038 stream) and its rep rebuilt
(reps.build — the cohort is premise-recheck-certified clean, W1 = I).
For every stored zero-jump subsegment (any_nonzero == False) of an
on-box functional wall:
  J1  the wall's stored line matches the rebuilt rep's wall (order
      join: stored wall list == rep wall list, in order);
  J2  the subsegment midpoint's OTHER-wall sign pattern identifies
      the two adjacent cells (patterns differing only in the wall's
      bit); both patterns exist in the rep table;
  J3  the re-derived gradient jump across the wall at that point
      (difference of the two cells' affine terms) is EXACTLY (0,0)
      — independently confirming the stored zero-jump census;
  J4  the two adjacent cells' affine terms are FULLY identical
      ((t0, t1, tb) all equal) — the glue is a certified no-op:
      the coarsened representation computes the same function,
      d = 0 EXACTLY (two affine pieces agreeing in gradient and on
      a shared segment are the same function).

PRE-COMMITTED VERDICT (frozen by the H020 record's own kill
condition): ANY subsegment failing J1–J4 = the glue is not exact =
machinery conflict = KILL recorded at seed.
"""
import importlib.util
import json
import os
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fg2 = _load("fg2", os.path.join(
    R, "experiments", "exp-041-fg2-jumpvector-skeleton", "run_fg2.py"))
fc1, reps = fg2.fc1, fg2.reps
NETS = fg2.NETS

fails = []
tot_sub = 0
tot_nets = 0
per_net = []

for netk in NETS:
    rr = json.load(open(os.path.join(
        R, "experiments", "exp-041-fg2-jumpvector-skeleton",
        f"results-net{netk}.json")))
    net, _ = fc1.random_net(netk)
    region = reps.build(net)["region"]
    rep_walls = [tuple(F(v) for v in w) for w in region["walls"]]
    stored = rr["ground"]["walls"]

    # J1: order join on stored vs rebuilt wall lists
    stored_lines = [tuple(F(v) for v in w["line"]) for w in stored]
    if stored_lines != rep_walls:
        fails.append((netk, "J1", "wall list order mismatch"))
        continue

    n_zero_seg = 0
    n_bad = 0
    for wi, w in enumerate(stored):
        if not w.get("on_box") or w.get("n_subseg", 0) == 0:
            continue
        if len(w["subsegments"]) != w["n_subseg"]:
            fails.append((netk, "J1", f"wall{wi} subseg count"))
            n_bad += 1
            continue
        for seg in w["subsegments"]:
            if seg["any_nonzero"]:
                continue
            tot_sub += 1
            n_zero_seg += 1
            # midpoint of the subsegment, on the wall line
            t = (F(seg["u"]) + F(seg["v"])) / 2
            a1, a2, c = rep_walls[wi]
            # wall parameterization (seg_of_line convention):
            # axis 0: x=t, y=alpha t+beta ; axis 1: x=alpha t+beta, y=t
            if a2 != 0 and abs(a2) >= abs(a1):
                alpha, beta = -a1 / a2, -c / a2
                p = (t, alpha * t + beta)
            else:
                alpha, beta = -a2 / a1, -c / a1
                p = (alpha * t + beta, t)
            # J2: other-wall signs at p
            bits = []
            for wj, (b1, b2, bc) in enumerate(rep_walls):
                if wj == wi:
                    bits.append(None)
                else:
                    v = b1 * p[0] + b2 * p[1] + bc
                    bits.append(1 if v >= 0 else 0)
            tbl = region["table"]
            terms = region["terms"]
            pat = {}
            ok_seg = True
            for bi in (0, 1):
                pi = 0
                for wj in range(len(rep_walls)):
                    b = bi if wj == wi else bits[wj]
                    pi = (pi << 1) | b
                if pi not in tbl:
                    fails.append((netk, "J2",
                                  f"wall{wi} pattern missing"))
                    ok_seg = False
                    break
                pat[bi] = terms[tbl[pi]]
            if not ok_seg:
                n_bad += 1
                continue
            # J3 + J4: re-derived jump == (0,0) and terms identical
            (t0l, t1l), tbl_l = pat[0]
            (t0h, t1h), tbl_h = pat[1]
            jump = (t0h - t0l, t1h - t1l)
            if jump != (F(0), F(0)):
                fails.append((netk, "J3", f"wall{wi} t={t} "
                              f"re-derived jump {jump} != 0"))
                n_bad += 1
                continue
            if (t0l, t1l, tbl_l) != (t0h, t1h, tbl_h):
                fails.append((netk, "J4", f"wall{wi} t={t} terms "
                              f"{pat[0]} vs {pat[1]} differ"))
                n_bad += 1
    per_net.append((netk, n_zero_seg, n_bad))
    tot_nets += 1

print(f"{'net':>4s} {'zero-jump subsegs':>18s} {'fails':>6s}")
for (k, nz, nb) in per_net:
    print(f"{k:4d} {nz:18d} {nb:6d}")
print()
print(f"nets joined: {tot_nets}/28 | zero-jump subsegments "
      f"verified: {tot_sub} | failures: {len(fails)}")
if fails:
    for f_ in fails[:10]:
        print("  FAIL", f_)
    print("ZERO-JUMP JOIN: KILL — the glue is not exact "
          "(machinery conflict), recorded at seed")
    raise SystemExit(1)
print("ZERO-JUMP JOIN: 100% CLEAN — every stored zero-jump "
      "subsegment re-derives to jump (0,0) from the rebuilt rep, "
      "and its adjacent affine pieces are FULLY IDENTICAL: the "
      "glue is a certified no-op (d = 0 exactly) on all "
      f"{tot_sub} subsegments across all 28 nets. The piece-merge "
      "census is a constructive simplification count.")
