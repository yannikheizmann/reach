#!/usr/bin/env python3
"""λ115 — post-run analysis: bar verdicts + crossover + tables.

Reads results-pointloc.json (the frozen raw census) and derives every
number that enters the report's results layer.  Bars are the
preregistered ones (report.md §6, commit 11dda74); this file only
evaluates them against the raw data — it invents no thresholds.
"""
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    return json.load(open(os.path.join(HERE, "results-pointloc.json")))


def classify(rec):
    """Per-net label: strict cheapest of {S, L, D} by mean op count."""
    s, l, d = (F(rec["mean_S"]), F(rec["mean_L"]), F(rec["mean_D"]))
    m = min(s, l, d)
    winners = [n for n, v in (("S", s), ("L", l), ("D", d)) if v == m]
    if len(winners) != 1:
        return "tie", (s, l, d)
    return winners[0], (s, l, d)


def main():
    d = load()
    primary = {k: v for k, v in d.items() if k.startswith("rand")}
    secondary = {k: v for k, v in d.items() if k.startswith("sec")}
    fails = {k: v for k, v in d.items()
             if v.get("status", "ok") != "ok"}
    print("nets loaded: %d primary, %d secondary, %d FAIL"
          % (len(primary), len(secondary), len(fails)))
    for k, v in fails.items():
        print("  FAIL %s: %s" % (k, v.get("status")))

    # ---- G1 audit across ALL nets
    g1_bad = []
    for nid, rec in d.items():
        if nid in fails:
            continue
        g = rec["g1_pass1"]
        if any(g[k] != 0 for k in ("S", "L", "D", "R", "B", "j",
                                   "Lrf", "Rrf")):
            g1_bad.append((nid, "pass1", g))
        if rec["g1_pass2_cnt"] != 0:
            g1_bad.append((nid, "pass2cnt", rec["g1_pass2_cnt"]))
        if rec["redgreen_mismatches"] < 1:
            g1_bad.append((nid, "redgreen", rec["redgreen_mismatches"]))
    print("G1 audit: %s" % ("ALL ZERO + red/green fired everywhere"
                            if not g1_bad else "VIOLATIONS: %s" % g1_bad))

    # ---- bar classification (primary cohort only)
    labels = {}
    rows = []
    for nid in sorted(primary, key=lambda k: int(k[4:])):
        rec = primary[nid]
        if nid in fails:
            continue
        lab, (s, l, dd) = classify(rec)
        labels[nid] = lab
        rows.append((nid, rec["n_cells"], s, l, dd, F(rec["mean_R"]),
                     F(rec["mean_B"]), lab))
    nS = sum(1 for v in labels.values() if v == "S")
    nD = sum(1 for v in labels.values() if v == "D")
    nL = sum(1 for v in labels.values() if v == "L")
    nT = sum(1 for v in labels.values() if v == "tie")
    n_ok = len(labels)
    print("\nPRIMARY cohort (%d gating nets): S-cheapest %d, "
          "D-cheapest %d, L-cheapest %d, ties %d"
          % (n_ok, nS, nD, nL, nT))
    if nS >= 15:
        bar = "BAR-WIN"
    elif nD >= 15:
        bar = "BAR-NEGATIVE"
    else:
        bar = "BAR-CONSTANTS"
    print(">>> %s fires (thresholds: WIN/NEGATIVE at >= 15/28 strict)"
          % bar)

    # S vs each alternative separately (boundary-datum detail)
    s_beats_l = sum(1 for r in rows if r[2] < r[3])
    s_beats_d = sum(1 for r in rows if r[2] < r[4])
    d_beats_l = sum(1 for r in rows if r[4] < r[3])
    print("S < L on %d/%d | S < D on %d/%d | D < L on %d/%d (primary)"
          % (s_beats_l, n_ok, s_beats_d, n_ok, d_beats_l, n_ok))

    # ---- the crossover datum (primary + secondary, cell-count axis)
    allrows = rows + [(nid, secondary[nid]["n_cells"],
                       F(secondary[nid]["mean_S"]),
                       F(secondary[nid]["mean_L"]),
                       F(secondary[nid]["mean_D"]),
                       F(secondary[nid]["mean_R"]),
                       F(secondary[nid]["mean_B"]),
                       classify(secondary[nid])[0])
                      for nid in secondary if nid not in fails]
    allrows.sort(key=lambda r: r[1])
    print("\ncrossover table (sorted by cell count):")
    print("net            cells  S(mean)      L(mean)      D(mean)   "
          "R(mean)   B(mean)   label")
    for r in allrows:
        print("%-12s %5d  %-12s %-12s %-9s %-9s %-9s %s"
              % (r[0], r[1], str(r[2])[:12], str(r[3])[:12],
                 str(r[4])[:9], str(r[5])[:9], str(r[6])[:9], r[7]))
    # c* per prereg: smallest c such that every net with cells >= c
    # has S < L (else "not crossed within probe")
    cs = sorted(set(r[1] for r in allrows))
    c_star = None
    for c in cs:
        if all(r[2] < r[3] for r in allrows if r[1] >= c):
            c_star = c
            break
    cD = None
    for c in cs:
        if all(r[2] < r[4] for r in allrows if r[1] >= c):
            cD = c
            break
    print("c* (S beats L universally at >= c* cells): %s"
          % (c_star if c_star is not None
             else "not crossed within probed scale"))
    print("c*_D (S beats D universally at >= c*_D cells): %s"
          % (cD if cD is not None else "never (within probed scale)"))

    # ---- storage + preprocessing summary
    print("\nstorage ratios (structure A bytes / bytes_region):")
    for r in [x for x in allrows]:
        nid = r[0]
        rec = d[nid]
        print("  %-12s A/region=%-10s B/region=%-10s A/cellsrep=%s "
              "nodes_B=%d Q*=%s"
              % (nid, rec["bytesA_x_region"], rec["bytesB_x_region"],
                 rec["bytesA_x_cellsrep"], rec["nodes_B"],
                 (rec["Qstar"][:12] if rec["Qstar"] else "never")))
    print("\nbuild ops (structure build, exact) + times:")
    for nid in [r[0] for r in allrows]:
        rec = d[nid]
        print("  %-12s build_ops=%d (%.1fs) rep_build=%.1fs "
              "nslabs=%d sumsep=%d"
              % (nid, rec["build_ops_total"], rec["t_structbuild_s"],
                 rec["t_repbuild_s"], rec["n_slabs"], rec["sum_seps"]))


if __name__ == "__main__":
    main()
