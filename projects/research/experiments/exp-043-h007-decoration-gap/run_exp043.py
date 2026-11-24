#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""run_exp043.py — the H007 decoration-gap census (REGISTERED
2026-11-20, pre-run).

DATED AMENDMENT 2026-11-21 (pre-launch; see the README's dated
amendment layer): the binding JOIN's target is corrected from
keys-fg-p1b.json's stored func column (KNOWN-DEFECTIVE post-λ97:
279 corrupt keys + 140 null skip keys; repair adjudicated bfefeda,
second hand f8babd1) to the POST-REPAIR AUTHORITATIVE column
results/postrepair-func-column-exp043.json (9,581 byte-matched
stored + 279 λ97-emitted + 140 G-140-emitted, assembled + committed
before this run). The diff is join-target lines ONLY: measurement
logic, the refinement-invariance check, the splits census, and the
entropy computation are untouched; the file-side P-B1 cross-check
still reads keys-fg-p1b.json's own rows verbatim.

BINDING SPEC: knowledge/frontiers/FG/PREREGISTRATION-H007-EXP043.md
(frozen before any run). This script implements that spec verbatim
and registers nothing new.

Launch condition (from the prereg): serial queue AFTER exp-042 AND
after FG-P1b has produced keys-fg-p1b.json (exp-039). NOT launched
at registration time.

What it does (see the prereg for frozen conventions):
  1. Regenerates the frozen E-FD-027-d ensemble (LCG seed 20261120,
     10,000 nets, FG-P1 convention verbatim).
  2. Per net: func_key = sha(region) [FG-P1 verbatim]; arr_key =
     sha(sorted walls-only canonical tuple) [H007's key]. Skips
     recorded by type, never dropped.
  3. JOIN (binding): verifies per-n func_key equality against
     FG-P1b's keys-fg-p1b.json; ANY mismatch = convention-drift
     anomaly -> record + FAIL LOUD + abort. par/struct keys taken
     from the file (share, do not duplicate compute).
  4. Refinement-chain integrity: same-func => same-arr must hold
     exactly (machinery invariance; violation = falsifier B, fail
     loud). File-side P-B1 (same-func => same-struct) recorded as a
     cross-check (FG-P1b's object, not a gate).
  5. Entropies H(func), H(arr) + H(par), H(struct) from the file;
     the gap; binding-bar regime verdict; arrangement support size
     (falsifier A guard); splits census with minimal-pair exhibits
     (LCG replay to the exhibited indices; walls + differing terms).
  6. Writes results/exp043-results.json + prints the summary.
"""
import importlib.util
import json
import hashlib
import math
import os
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
FGP1B_KEYS = os.path.join(
    R, "experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json")
OUT_PATH = os.path.join(HERE, "results", "exp043-results.json")
# DATED AMENDMENT 2026-11-21: the post-repair authoritative func
# column (join target; see the README's dated amendment layer).
POSTREPAIR_KEYS = os.path.join(
    HERE, "results", "postrepair-func-column-exp043.json")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def H(counter):
    tot = sum(counter.values())
    if tot == 0:
        return 0.0
    return -sum((c / tot) * math.log2(c / tot) for c in counter.values())


def net_at(g, v):
    """One net from the LCG stream (FG-P1 construction verbatim)."""
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


def main():
    t0 = time.time()
    # ---- JOIN input (binding precondition) ------------------------
    if not os.path.exists(FGP1B_KEYS):
        print("ABORT: keys-fg-p1b.json not found — FG-P1b must "
              "complete first (see the prereg's launch condition).")
        sys.exit(2)
    with open(FGP1B_KEYS) as fh:
        fg_rows = json.load(fh)
    print("loaded keys-fg-p1b.json: %d rows" % len(fg_rows))
    # DATED AMENDMENT 2026-11-21 (join-target lines only): load the
    # post-repair authoritative func column and serve ITS func keys
    # as the join target (by_n's func values); the file's stored
    # func column is KNOWN-DEFECTIVE (279 corrupt + 140 null keys).
    # par/struct keys still come from the file; the file-side P-B1
    # cross-check below still iterates fg_rows' own rows verbatim.
    if not os.path.exists(POSTREPAIR_KEYS):
        print("ABORT: post-repair func column not found — assemble "
              "it first (assemble_postrepair_column.py; see the "
              "README's dated amendment layer).")
        sys.exit(2)
    with open(POSTREPAIR_KEYS) as fh:
        pr_rows = json.load(fh)
    if len(pr_rows) != 10000:
        print("ABORT: post-repair column must carry 10000 rows, "
              "got %d" % len(pr_rows))
        sys.exit(2)
    pr_func = {r["n"]: r["func"] for r in pr_rows}
    by_n = {r["n"]: dict(r, func=pr_func[r["n"]]) for r in fg_rows}

    # ---- main pass --------------------------------------------------
    g = lcg(20261120)

    def v():
        return F(next(g) % 5 - 2)

    arr_c, func_c = Counter(), Counter()
    skips = Counter()
    arr_of_func = defaultdict(set)
    rows = []
    n = 0
    while n < 10000:
        net = net_at(g, v)
        n += 1
        fk = None
        ak = None
        try:
            region = reps.build(net)["region"]
            fk = sha(region)
            arr = sorted([[str(a), str(b), str(c)]
                          for (a, b, c) in region["walls"]])
            ak = sha(arr)
        except Exception as e:
            skips[type(e).__name__] += 1
        if fk is not None:
            func_c[fk] += 1
            arr_c[ak] += 1
            arr_of_func[fk].add(ak)
        rows.append({"n": n, "func": fk, "arr": ak})
        if n % 1000 == 0:
            print("  ... %d/10000 (%.0fs, skips: %s)"
                  % (n, time.time() - t0, dict(skips)))

    # ---- JOIN verification (binding: fail loud) ---------------------
    mismatches = []
    for r in rows:
        fr = by_n.get(r["n"])
        if fr is None:
            mismatches.append((r["n"], "MISSING-ROW", None, None))
        elif fr["func"] != r["func"]:
            mismatches.append((r["n"], "FUNC-KEY", r["func"],
                               fr["func"]))
    if mismatches:
        print("JOIN MISMATCH ABORT: %d mismatches (first 5: %s)"
              % (len(mismatches), mismatches[:5]))
        with open(OUT_PATH, "w") as fh:
            os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
            json.dump({"status": "JOIN_MISMATCH_ABORT",
                       "mismatches": mismatches[:100],
                       "n_mismatches": len(mismatches)}, fh, indent=1)
        sys.exit(1)
    print("JOIN OK: 10000/10000 func_key equality vs the post-repair "
          "column (amendment 2026-11-21)")

    # ---- refinement-chain integrity (falsifier B: fail loud) -------
    viol = [fk for fk, s in arr_of_func.items() if len(s) > 1]
    if viol:
        print("MACHINERY ANOMALY ABORT (falsifier B): %d func "
              "classes with >1 arrangement" % len(viol))
        with open(OUT_PATH, "w") as fh:
            json.dump({"status": "MACHINERY_ANOMALY_ABORT",
                       "violating_func_classes": len(viol),
                       "exhibits": viol[:10]}, fh, indent=1)
        sys.exit(1)
    print("refinement integrity same-func=>same-arr: PASS")

    # ---- file-side P-B1 cross-check (recorded, not a gate) ---------
    par_c, struct_c = Counter(), Counter()
    by_func_struct = defaultdict(set)
    for r in fg_rows:
        par_c[r["par"]] += 1
        if r["struct"] is not None:
            struct_c[r["struct"]] += 1
        if r["func"] is not None and r["struct"] is not None:
            by_func_struct[r["func"]].add(r["struct"])
    pb1_splits = sum(1 for s in by_func_struct.values() if len(s) > 1)

    # ---- entropies + the gap ----------------------------------------
    h_func, h_arr = H(func_c), H(arr_c)
    h_par, h_struct = H(par_c), H(struct_c)
    gap = h_func - h_arr
    gap_frac = gap / h_func if h_func else None

    # ---- splits census (P3) ------------------------------------------
    func_of_arr = defaultdict(set)
    nets_of_arr = defaultdict(list)
    for r in rows:
        if r["arr"] is not None:
            func_of_arr[r["arr"]].add(r["func"])
            nets_of_arr[r["arr"]].append(r["n"])
    split_arrs = sorted(
        [ak for ak, s in func_of_arr.items() if len(s) > 1],
        key=lambda ak: (-len(func_of_arr[ak]), ak))
    exhibits = []
    for ak in split_arrs[:5]:
        pair_ns = []
        seen_funcs = set()
        for nn in nets_of_arr[ak]:
            fr = by_n[nn]
            if fr["func"] not in seen_funcs:
                seen_funcs.add(fr["func"])
                pair_ns.append(nn)
            if len(pair_ns) == 2:
                break
        # LCG replay to the exhibited indices for walls + terms
        g2 = lcg(20261120)

        def v2():
            return F(next(g2) % 5 - 2)

        repl = {}
        nn_max = max(pair_ns)
        k = 0
        while k < nn_max:
            net2 = net_at(g2, v2)
            k += 1
            if k in pair_ns:
                region2 = reps.build(net2)["region"]
                walls2 = sorted(
                    [[str(a), str(b), str(c)]
                     for (a, b, c) in region2["walls"]])
                terms2 = []
                for ((ta_, tb_), tbb) in region2["terms"]:
                    terms2.append([[str(ta_), str(tb_)], str(tbb)])
                repl[k] = {"walls": walls2, "terms": terms2}
        exhibits.append({"arr_key": ak,
                         "n_funcs": len(func_of_arr[ak]),
                         "nets": pair_ns,
                         "net_regions": {str(kk): repl[kk]
                                         for kk in pair_ns}})

    # ---- binding bars + falsifier A ----------------------------------
    if gap_frac is not None and gap_frac < 0.1:
        regime = "ARRANGEMENT-DOMINANT"
    elif gap_frac is not None and gap_frac > 0.5:
        regime = "DECORATION-DOMINANT"
    else:
        regime = "MEASURED-MIDDLE"
    falsifier_a = len(arr_c) < 50

    singlet_arr = sum(1 for c in arr_c.values() if c == 1)
    singlet_func = sum(1 for c in func_c.values() if c == 1)

    res = {
        "status": "OK",
        "nets": n,
        "survivors": sum(func_c.values()),
        "skips": dict(skips),
        "H_func": h_func, "H_arr": h_arr,
        "H_par": h_par, "H_struct": h_struct,
        "gap_bits": gap,
        "gap_frac_of_H_func": gap_frac,
        "regime_verdict": regime,
        "distinct_arr": len(arr_c),
        "distinct_func": len(func_c),
        "distinct_par": len(par_c),
        "distinct_struct": len(struct_c),
        "falsifier_A_ensemble_limited": falsifier_a,
        "refinement_same_func_same_arr": "PASS",
        "join_vs_postrepair_column":
            "OK (10000/10000 func_key equality; amendment 2026-11-21)",
        "PB1_cross_check_func_classes_split_by_struct": pb1_splits,
        "split_arr_classes": len(split_arrs),
        "largest_split_n_funcs": (len(func_of_arr[split_arrs[0]])
                                  if split_arrs else 0),
        "split_size_distribution": dict(
            Counter(len(func_of_arr[ak]) for ak in split_arrs)),
        "singleton_frac_arr": singlet_arr / max(len(arr_c), 1),
        "singleton_frac_func": singlet_func / max(len(func_c), 1),
        "exhibits": exhibits,
        "seconds": round(time.time() - t0, 1),
        "prereg": "knowledge/frontiers/FG/"
                  "PREREGISTRATION-H007-EXP043.md",
    }
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w") as fh:
        json.dump(res, fh, indent=1, default=str)

    print()
    print("=" * 64)
    print("H(func)=%.4f  H(arr)=%.4f  gap=%.4f bits (%.2f%% of H(func))"
          % (h_func, h_arr, gap,
             100 * gap_frac if gap_frac is not None else -1))
    print("REGIME: %s" % regime)
    print("support: %d distinct arrangements, %d distinct functions"
          % (len(arr_c), len(func_c)))
    print("falsifier A (support < 50): %s" % falsifier_a)
    print("split arr classes: %d (largest carries %d funcs)"
          % (len(split_arrs), res["largest_split_n_funcs"]))
    print("PB1 cross-check (file): %d func classes split by struct"
          % pb1_splits)
    print("wrote %s  (%.0fs)" % (OUT_PATH, res["seconds"]))


if __name__ == "__main__":
    main()
