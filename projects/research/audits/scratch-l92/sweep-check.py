#!/usr/bin/env python3
"""exp-039 integrity-sweep landing checker (orchestrator, staged
2026-11-21 late; the sweep itself is NOT YET RUN — this checker is
written against the FROZEN sweep script's output schema and the
FROZEN census constants, and is red/green tested on a synthetic
fixture BEFORE the sweep fires).

INDEPENDENT verification of integrity-sweep-results.json — the sweep's
own aggregates are NOT trusted. Checks:

  A. S1 bars: par_match == 10000 (stream determinism), func_match ==
     9860 (every survivor's rebuilt func_key byte-matches stored).
     NOTE the sweep script counts func mismatches WITHOUT aborting;
     the checker treats func_match < 9860 as a LOUD failure.
  B. Count arithmetic: n_skips == 140 == the stored skip set
     (re-derived from keys-fg-p1b.json), len(corrupt) == n_corrupt,
     n_clean == 10000 - skips - corrupt.
  C. Corrupt entry well-formedness: unique n in 1..10000, n NOT in
     the stored skip set (skips never reach grid_check), n_fails >= 1,
     first has 1..3 entries, each [point(2 strs), got(str|None),
     want(str)], n_fails >= len(first).
  D. With-corrupt values MUST reproduce the census originals
     (results-fg-p1b.json): H_func 11.52910086205841, H_par
     13.287712379549449, distinct 7930/10000, ratio 0.8676512956287613.
  E. Clean-subset sanity: distinct_par_clean == n_clean (all 10,000
     par tuples distinct per the census), ratio arithmetic.
  F. Spot re-derivation (default ON; seconds-scale): re-derive nets
     from the LCG stream (seed 20261120, 14 draws/net, frozen draw
     order W1,b1,W2,b2,outw), recompute par_key (must byte-match the
     stored row), rebuild, re-run the certified-box grid check.
     Reported-corrupt ns MUST fail again with the SAME n_fails;
     sampled clean survivors MUST pass.

Usage:
  python3 sweep-check.py                 # full check incl. 8+6 spot
  python3 sweep-check.py --nospot        # JSON checks only
  python3 sweep-check.py --spot-n 5,17   # explicit spot ns
  python3 sweep-check.py --results PATH # alternate results file
"""
import io
import contextlib
import json
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
KEYS = os.path.join(R, "experiments", "exp-039-fg1-entropy-headroom",
                   "keys-fg-p1b.json")
RESULTS = os.path.join(HERE, "integrity-sweep-results.json")

CENSUS = {"H_func": 11.52910086205841, "H_par": 13.287712379549449,
          "distinct_func": 7930, "distinct_par": 10000,
          "survivors": 9860, "skips": 140,
          "ratio_func_par": 0.8676512956287613}

fails = []


def check(cond, msg):
    print(("[PASS] " if cond else "[FAIL] ") + msg)
    if not cond:
        fails.append(msg)


def main():
    args = sys.argv[1:]
    nospot = "--nospot" in args
    spot_n = None
    if "--spot-n" in args:
        spot_n = [int(x) for x in
                 args[args.index("--spot-n") + 1].split(",")]
    respath = (args[args.index("--results") + 1]
               if "--results" in args else RESULTS)

    check(os.path.exists(respath), f"results file present: {respath}")
    with open(respath) as f:
        res = json.load(f)
    with open(KEYS) as f:
        rows = json.load(f)
    check(len(rows) == 10000, f"keys-fg-p1b.json has 10,000 rows")
    stored_skip = {r["n"] for r in rows if r["func"] is None}
    check(len(stored_skip) == CENSUS["skips"],
          f"stored skip set == 140 (got {len(stored_skip)})")

    # ---- A: S1 bars -------------------------------------------------
    check(res["par_match"] == 10000,
          f"S1 par_match == 10000 (got {res['par_match']}) — "
          f"stream + stored par keys byte-identical")
    check(res["func_match"] == CENSUS["survivors"],
          f"S1 func_match == 9860 (got {res['func_match']}) — "
          f"rebuilt func keys byte-match stored on EVERY survivor")

    # ---- B: count arithmetic ---------------------------------------
    corrupt = res["corrupt"]
    check(res["n_skips"] == CENSUS["skips"],
          f"n_skips == 140 (got {res['n_skips']})")
    check(len(corrupt) == res["n_corrupt"],
          f"len(corrupt) {len(corrupt)} == n_corrupt "
          f"{res['n_corrupt']}")
    check(res["n_clean"] == 10000 - res["n_skips"] - res["n_corrupt"],
          f"n_clean arithmetic: {res['n_clean']} == 10000 - "
          f"{res['n_skips']} - {res['n_corrupt']}")

    # ---- C: corrupt entry well-formedness ---------------------------
    ns = [c["n"] for c in corrupt]
    check(len(set(ns)) == len(ns), "corrupt ns unique")
    check(all(1 <= n <= 10000 for n in ns), "corrupt ns in 1..10000")
    check(not [n for n in ns if n in stored_skip],
          "no corrupt n inside the stored skip set")
    bad = []
    for c in corrupt:
        if (not isinstance(c.get("n_fails"), int)
                or c["n_fails"] < 1
                or not (1 <= len(c.get("first", [])) <= 3)
                or c["n_fails"] < len(c["first"])
                or not all(
                    len(e) == 3 and isinstance(e[0], list)
                    and len(e[0]) == 2
                    and (e[1] is None or isinstance(e[1], str))
                    and isinstance(e[2], str)
                    for e in c["first"])):
            bad.append(c["n"])
    check(not bad, f"corrupt entry shapes well-formed (bad: {bad[:5]})")

    # ---- D: with-corrupt reproduces the census ----------------------
    check(abs(res["H_func_withcorrupt"] - CENSUS["H_func"]) < 1e-9,
          f"H_func_withcorrupt {res['H_func_withcorrupt']} reproduces "
          f"census {CENSUS['H_func']}")
    check(abs(res["H_par_withcorrupt"] - CENSUS["H_par"]) < 1e-9,
          f"H_par_withcorrupt {res['H_par_withcorrupt']} reproduces "
          f"census {CENSUS['H_par']}")
    check(res["distinct_func_withcorrupt"] == CENSUS["distinct_func"],
          f"distinct_func_withcorrupt "
          f"{res['distinct_func_withcorrupt']} == 7930")
    check(res["distinct_par_withcorrupt"] == CENSUS["distinct_par"],
          f"distinct_par_withcorrupt "
          f"{res['distinct_par_withcorrupt']} == 10000")
    check(abs(res["ratio_func_par_withcorrupt"]
              - CENSUS["ratio_func_par"]) < 1e-9,
          f"ratio_func_par_withcorrupt "
          f"{res['ratio_func_par_withcorrupt']} reproduces census "
          f"{CENSUS['ratio_func_par']}")

    # ---- E: clean-subset sanity -------------------------------------
    check(res["distinct_par_clean"] == res["n_clean"],
          f"distinct_par_clean {res['distinct_par_clean']} == n_clean "
          f"{res['n_clean']} (all par tuples distinct)")
    check(0 < res["distinct_func_clean"]
          <= CENSUS["distinct_func"],
          f"distinct_func_clean {res['distinct_func_clean']} in "
          f"(0, 7930]")
    if res["H_par_clean"]:
        check(abs(res["ratio_func_par_clean"]
                  - res["H_func_clean"] / res["H_par_clean"]) < 1e-9,
              f"ratio_func_par_clean arithmetic "
              f"{res['ratio_func_par_clean']}")
    else:
        check(res["ratio_func_par_clean"] is None,
              "H_par_clean == 0 ⟹ ratio is None")
    # context only (NOT a gate): the prereg motivation estimated
    # 250–350 corrupt survivors.
    print(f"[ctx ] n_corrupt = {res['n_corrupt']} "
          f"(prereg estimate 250-350; estimate is NOT a bar)")

    # ---- F: spot re-derivation --------------------------------------
    if not nospot:
        if spot_n is None:
            import random
            rnd = random.Random(20261121)
            spot_corrupt = (ns[:8] if len(ns) <= 8
                            else rnd.sample(ns, 8))
            clean_pool = [n for n in range(1, 10001)
                          if n not in stored_skip and n not in set(ns)]
            spot_clean = rnd.sample(clean_pool, 6)
            spot_n = spot_corrupt + spot_clean
        spot(spot_n, corrupt, rows)
    elif spot_n is not None:
        spot(spot_n, corrupt, rows)

    print("=" * 60)
    if fails:
        print(f"SWEEP-CHECK: {len(fails)} FAILURES")
        for m in fails:
            print("  -", m)
        sys.exit(1)
    print("SWEEP-CHECK: ALL PASS — sweep results independently "
          "re-verified")
    print(f"  corrupt = {res['n_corrupt']} / "
          f"{CENSUS['survivors']} survivors; clean = "
          f"{res['n_clean']}")
    print(f"  H_func_clean = {res['H_func_clean']} | H_par_clean = "
          f"{res['H_par_clean']} | ratio_clean = "
          f"{res['ratio_func_par_clean']}")


def spot(spot_ns, corrupt, rows):
    """Re-derive nets from the LCG stream and re-run the certified-box
    grid check. Reported-corrupt ns must fail with the same n_fails;
    others must pass. Also byte-checks each spot net's par_key against
    the stored row."""
    import hashlib
    import importlib.util

    def _load(name, path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
        return mod

    fd27 = _load("fd27", os.path.join(
        R, "experiments", "exp-027-reduced-wall-dags", "run_fd27.py"))
    rp, reps = fd27.rp, fd27.reps
    tropics = _load("tropics", os.path.join(
        R, "experiments", "exp-017-tropical-sizes-probe", "tropics.py"))

    def sha(obj):
        return hashlib.sha256(json.dumps(
            obj, sort_keys=True, default=str).encode()).hexdigest()

    nfails_map = {c["n"]: c["n_fails"] for c in corrupt}
    corrupt_set = set(nfails_map)

    for n in spot_ns:
        # replay the stream from the seed (14 draws per net)
        x = 20261120
        draws = []

        def v():
            nonlocal x
            x = (1664525 * x + 1013904223) % (2 ** 32)
            return F(x % 5 - 2)

        for _ in range(14 * (n - 1)):
            v()
        W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
        outw = [v(), v()]
        net = rp.Net([2, 2, 2, 1],
                     [(W1, b1), (W2, b2), ([outw], [F(0)])])
        pk = sha([[[str(x) for x in r] for r in W1],
                  [str(x) for x in b1],
                  [[str(x) for x in r] for r in W2],
                  [str(x) for x in b2], [str(x) for x in outw]])
        row = rows[n - 1]
        check(row["par"] == pk,
              f"spot n={n}: par_key re-derived from the stream "
              f"byte-matches the stored row")
        try:
            rep = reps.build(net)
        except Exception as e:
            check(row["func"] is None,
                  f"spot n={n}: reps.build raised ({type(e).__name__}) "
                  f"— acceptable ONLY for skip rows")
            continue
        # certified_box returns (constraints_list, M) — the scalar is
        # SECOND (the frozen sweep had this inverted; dated fix
        # 2026-11-21, caught by this very selftest before launch).
        _, M = tropics.certified_box(net)
        gfails = reps.grid_check(net, rep, F(-M), F(M), F(1, 2))
        if n in corrupt_set:
            check(bool(gfails),
                  f"spot n={n}: reported-corrupt FAILS again on "
                  f"re-derivation ({len(gfails)} fails)")
            check(len(gfails) == nfails_map[n],
                  f"spot n={n}: n_fails reproduces exactly "
                  f"({len(gfails)} == {nfails_map[n]})")
        else:
            check(not gfails,
                  f"spot n={n}: sampled-clean survivor PASSES on "
                  f"re-derivation")


if __name__ == "__main__":
    main()
