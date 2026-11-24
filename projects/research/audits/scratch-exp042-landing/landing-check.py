#!/usr/bin/env python3
"""exp-042 landing checker (orchestrator, staged 2026-11-21).

INDEPENDENT re-derivation of the landing aggregates from the raw
per-net records in results/exp042-results.json — the run's own
results["bars"] is NOT trusted; every fraction, stratum, count, and
bar verdict is recomputed from per_wall classes per the FROZEN
conventions (PREREGISTRATION-H008-EXP042.md) and must match exactly.

Stratum rule (frozen, re-implemented here independently of
run_exp042.net_stratum):
  collapsed            : W == 0
  out-of-pocket        : any wall class == "SHEAF"
  structural-in-pocket : all walls "CK-const" (and at least one)
  functional-affine    : all in (DEAD, NO-SEG, NO-SAMPLE)
  mixed                : otherwise

Usage:
  python3 landing-check.py [results.json]   # default: the real results
  python3 landing-check.py --replay         # + 3-net cohort replay
"""
import json
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
RES = ARGS[0] if ARGS else os.path.normpath(os.path.join(
    HERE, "..", "..", "experiments", "exp-042-h008-pocket-tilt",
    "results", "exp042-results.json"))

fails = []


def check(cond, msg):
    print(("[PASS] " if cond else "[FAIL] ") + msg)
    if not cond:
        fails.append(msg)


def stratum_of(W, per_wall):
    if W == 0:
        return "collapsed"
    classes = [r["class"] for r in per_wall]
    if not classes:
        return "collapsed"          # defensive; W==0 path
    if any(c == "SHEAF" for c in classes):
        return "out-of-pocket"
    if all(c == "CK-const" for c in classes):
        return "structural-in-pocket"
    if all(c in ("DEAD", "NO-SEG", "NO-SAMPLE") for c in classes):
        return "functional-affine"
    return "mixed"


def main():
    check(os.path.exists(RES), f"results file present: {RES}")
    with open(RES) as f:
        results = json.load(f)
    tr, rn = results["trained"], results["random"]

    # ---- cohort integrity ------------------------------------------
    exp_tr = {f"{t}-a{a}-s{s}"
              for t in ("pwl3", "fold", "bump", "xor4")
              for a in range(3) for s in range(3)}
    exp_rn = {f"rnd-a{a}-s{s}" for a in range(3) for s in range(3)}
    check(set(tr) == exp_tr - {r["tag"] for r in results["attrition"]},
          f"trained tags = 36-minus-attrition (got {len(tr)}, "
          f"attrition {len(results['attrition'])})")
    check(set(rn) == exp_rn, f"random tags = 9 (got {len(rn)})")
    check(len(tr) + len(results["attrition"]) == 36,
          "trained + attrition == 36")

    # ---- per-record re-derivation ----------------------------------
    bad_stratum, bad_ck, bad_W = [], [], []
    for tag, rec in list(tr.items()) + list(rn.items()):
        pw = rec["walls"]
        if len(pw) != rec["W"]:
            bad_W.append(tag)
        ck = sum(1 for w in pw if w["class"] == "CK-const")
        if ck != rec["ck_walls"]:
            bad_ck.append(tag)
        if stratum_of(rec["W"], pw) != rec["stratum"]:
            bad_stratum.append((tag, rec["stratum"],
                                stratum_of(rec["W"], pw)))
    check(not bad_W, f"W == len(per-wall records) on all "
                     f"({len(tr)+len(rn)} nets; bad: {bad_W[:5]})")
    check(not bad_ck, f"ck_walls == #CK-const classes on all "
                      f"(bad: {bad_ck[:5]})")
    check(not bad_stratum, f"stratum re-derivation matches on all "
                           f"(bad: {bad_stratum[:5]})")

    # ---- bars: independent recomputation ---------------------------
    trv, rnv = list(tr.values()), list(rn.values())

    def sip_exact(rs):
        nc = [r for r in rs if r["W"] > 0]
        return (F(sum(1 for r in nc
                      if r["stratum"] == "structural-in-pocket"),
                  len(nc))) if nc else None

    t13_nc = [r for r in trv if r["task"] in ("pwl3", "fold")
              and r["W"] > 0]
    t13_sip = [r for r in t13_nc
               if r["stratum"] == "structural-in-pocket"]
    t4_nc = [r for r in trv if r["task"] == "bump" and r["W"] > 0]
    t4_sip = [r for r in t4_nc
              if r["stratum"] == "structural-in-pocket"]
    # EXACT fractions from integer counts (the run stores float
    # division results; compare numerically with tight tolerance and
    # recompute the BAR BOOLEANS exactly from the integer counts).
    exact13 = (F(len(t13_sip), len(t13_nc))) if t13_nc else None
    exact4 = (F(len(t4_sip), len(t4_nc))) if t4_nc else None
    frac13 = float(exact13) if exact13 is not None else None
    frac4 = float(exact4) if exact4 is not None else None
    exact_ctl = sip_exact(rnv)
    frac_ctl = float(exact_ctl) if exact_ctl is not None else None
    ctl_walls = sum(r["W"] for r in rnv)
    ctl_ck = sum(r["ck_walls"] for r in rnv)
    exact_ckfrac = (F(ctl_ck, ctl_walls)) if ctl_walls else None
    ctl_ck_frac = float(exact_ckfrac) if exact_ckfrac is not None else None

    b = results["bars"]
    check(b["n_t13_noncollapsed"] == len(t13_nc),
          f"n_t13_noncollapsed {b['n_t13_noncollapsed']} == {len(t13_nc)}")
    check(b["n_t13_structural_in_pocket"] == len(t13_sip),
          f"n_t13_sip {b['n_t13_structural_in_pocket']} == {len(t13_sip)}")
    for name, mine in (("frac_t13_sip", frac13),
                       ("frac_t4_sip", frac4),
                       ("frac_control_sip", frac_ctl),
                       ("control_ck_wall_fraction", ctl_ck_frac)):
        theirs = b[name]
        ok = (theirs is None and mine is None) or (
            theirs is not None and mine is not None
            and abs(float(F(str(theirs))) - mine) < 1e-12)
        check(ok, f"{name}: run {theirs} == recomputed "
                  f"{str(mine) if mine is not None else None} "
                  f"(exact {exact13 if name=='frac_t13_sip' else exact4 if name=='frac_t4_sip' else exact_ctl if name=='frac_control_sip' else exact_ckfrac})")

    BAR1 = bool(exact13 is not None and exact13 >= F(2, 3)
                and exact_ctl is not None and exact13 > exact_ctl)
    BAR2 = bool(exact13 is not None and exact4 is not None
                and exact13 > exact4)
    BAR3 = bool(exact_ckfrac is not None and exact_ckfrac < F(1, 2))
    check(b["BAR1"] == BAR1, f"BAR1 {b['BAR1']} == recomputed {BAR1} "
          f"(frac13={frac13}, >=2/3: {frac13 is not None and frac13 >= F(2,3)}, "
          f"ctl={frac_ctl})")
    check(b["BAR2"] == BAR2, f"BAR2 {b['BAR2']} == recomputed {BAR2} "
          f"(frac13={frac13} vs frac4={frac4})")
    check(b["BAR3"] == BAR3, f"BAR3 {b['BAR3']} == recomputed {BAR3} "
          f"(ctl_ck_frac={ctl_ck_frac})")
    V = bool(BAR1 and BAR2 and BAR3)
    check(b["VERDICT_pocket_pull_confirmed"] == V,
          f"VERDICT {b['VERDICT_pocket_pull_confirmed']} == recomputed {V}")

    fA = bool(exact13 is not None and exact_ctl is not None
              and exact13 <= exact_ctl)
    fB = bool(exact13 is not None and exact4 is not None
              and exact13 == exact4 and exact4 > 0)
    fC = not BAR3
    check(b["falsifier_A_no_tilt"] == fA, f"falsifier A {b['falsifier_A_no_tilt']} == {fA}")
    check(b["falsifier_B_training_generic"] == fB, f"falsifier B {b['falsifier_B_training_generic']} == {fB}")
    check(b["falsifier_C_universe_artifact"] == fC, f"falsifier C {b['falsifier_C_universe_artifact']} == {fC}")

    # ---- collapsed / secondary sanity ------------------------------
    cc = b["collapsed_counts"]
    rc = {t: sum(1 for r in trv if r["task"] == t and r["W"] == 0)
          for t in ("pwl3", "fold", "bump", "xor4")}
    check(cc == rc, f"collapsed_counts {cc} == {rc}")

    ls = b["learned_subset_t13"]
    check(ls["n"] == sum(1 for r in t13_nc if r["final_mse"] < 0.1),
          f"learned_subset n {ls['n']}")
    check(ls["n_sip"] == sum(1 for r in t13_nc if r["final_mse"] < 0.1
                             and r["stratum"] == "structural-in-pocket"),
          f"learned_subset n_sip {ls['n_sip']}")

    print()
    if "--replay" in sys.argv:
        replay3(results)

    print("=" * 60)
    if fails:
        print(f"LANDING-CHECK: {len(fails)} FAILURES")
        for m in fails:
            print("  -", m)
        sys.exit(1)
    print("LANDING-CHECK: ALL PASS — aggregates independently "
          "re-verified from raw records")
    print(f"  frac_t13_sip = {frac13} | frac_t4 = {frac4} | "
          f"ctl = {frac_ctl} | ctl_ck_frac = {ctl_ck_frac}")
    print(f"  BAR1={BAR1} BAR2={BAR2} BAR3={BAR3} -> "
          f"pocket-pull CONFIRMED at probe grade: {V}")


def replay3(results):
    """Deterministic 3-net replay: cohort reproducibility spot-check."""
    import io
    import contextlib
    import importlib.util
    rdir = os.path.normpath(os.path.join(HERE, "..", ".."))
    spec = importlib.util.spec_from_file_location(
        "cen", os.path.join(rdir, "experiments",
                            "exp-024-trained-net-scale-probe",
                            "census.py"))
    cen = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(cen)
    ok = 0
    for tag in ("pwl3-a0-s0", "fold-a1-s2", "bump-a2-s1"):
        rec = results["trained"][tag]
        ti = cen.TASKS.index(rec["task"])
        X, y = cen.make_task(rec["task"], 300, cen.TASK_SEED[rec["task"]])
        # DATED FIX (orchestrator, 2026-11-21 night, at exp-042's landing):
        # rec["arch"] is the 2-char arch id ("a1"), not the full tag — the
        # seed digit is the tag's last char. First replay pass crashed on
        # arch[4] (IndexError); aggregate mode was unaffected (ALL PASS).
        seed = 1000 + 100 * ti + 10 * int(rec["arch"][1]) + int(tag[-1])
        Ws, bs = cen.train_mlp(cen.ARCHS[int(rec["arch"][1])], X, y, seed)
        mse = float(((cen.f_float(Ws, bs, X).ravel() - y) ** 2).mean())
        check(abs(mse - rec["final_mse"]) < 1e-12,
              f"replay {tag}: mse {mse} == recorded {rec['final_mse']}")
        check(seed == rec["seed"], f"replay {tag}: seed {seed}")
        ok += 1
    print(f"  (replayed {ok} nets deterministically)")


if __name__ == "__main__":
    main()
