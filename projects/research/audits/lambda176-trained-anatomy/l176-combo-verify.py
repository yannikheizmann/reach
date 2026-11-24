#!/usr/bin/env python3
"""l176 combo-class mechanism co-report — POST-RUN record arithmetic.

Dated 2026-11-23. A read-only DERIVED verification over the REGISTERED
record results-l176.json (sha 34ed78f1293d3788c1d2c2bc5372c5a596b
31586f16330bfb31ebe32be63c8a5). It does NOT re-classify any pair,
does NOT touch the frozen classes/bars (report §3/§2), runs NO net
rebuild, imports NO frozen module (no census.py / l173 / l157) —
json + fractions only. Its object is the combo class's absorption
mechanism, stated as a DERIVED identity under the frozen term
convention (tropics subset_cells: the piece term = b3 + sum over
active l2 units of w3[k] * form_k, the convention the registered
run already carried):

For each combo pair the record stores: exactly one switcher
(l1 unit i, global map M, A==B), the dmap units (active l2 units
whose near-segment masked forms change), and the exact-Fraction
maps on both sides. If (i) every dmap form difference is an exact
scalar multiple c_k * M, (ii) no l2 active-bit changes (the only
switcher is l1), then the two sides' term difference is exactly
(sum_{k in dmap} w3[k] * c_k) * M; the measured term equality
with M != 0 then FORCES the zero output-column identity
sum_{k in dmap} w3[k] * W2[k][i] = 0 (c_k == W2[k][i]).

This script verifies (i)+(ii)+M != 0 for ALL 58 combo pairs from
the record alone, recovers c_k as exact Fractions, and cross-tabs
the switchers against the net's census dead_units (the e2b
zero-contribution convention: globally output-dead vs
piece-local cancelation). Runtime: seconds, uncounted read-only
co-report (single process, __main__-guarded).
"""

import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "results-l176.json")


def frac3(t):
    return tuple(Fraction(s) for s in t)


def scalar_multiple(diff, M):
    """Return c with diff == c*M componentwise (exact), else None."""
    c = None
    for d, m in zip(diff, M):
        if m != 0:
            ck = d / m
            if c is None:
                c = ck
            elif c != ck:
                return None
    if c is None:            # M == (0,0,0)
        return None
    if all(d == c * m for d, m in zip(diff, M)):
        return c
    return None


def main():
    rec = json.load(open(REC))
    n_combo = 0
    n_check_ok = 0
    n_m_zero = 0
    n_l2_switcher = 0
    n_bad_multiple = 0
    n_maps_extra = 0
    dmap_hist = {}
    c_nonzero = 0
    c_total = 0
    dead_split = {"dead": 0, "non_dead": 0}
    per_pair = []
    for tag, net in sorted(rec["nets"].items()):
        if net.get("status") != "OK":
            continue
        dead = {tuple(u) for u in net["f1_control"]["dead_units"]}
        for p in net["attribution"]["pairs"]:
            if p["class"] != "combo":
                continue
            n_combo += 1
            sw = p["switchers"]
            assert len(sw) == 1, (tag, p["cells"], "multi-switcher")
            layer, idx = sw[0][0].split(":")
            idx = int(idx)
            if layer != "l1":
                n_l2_switcher += 1
                continue
            key = f"l1:{idx}"
            ms = p["maps_switch"]
            mA, mB = frac3(ms[key]["A"]), frac3(ms[key]["B"])
            assert mA == mB, (tag, p["cells"], "l1 map not global")
            M = mA
            if M == (0, 0, 0):
                n_m_zero += 1
                continue
            # every map-changing unit accounted for
            expect = {key} | set(p["dmap_units"])
            if set(ms.keys()) != expect:
                n_maps_extra += 1
                continue
            cs = {}
            ok = True
            for k in p["dmap_units"]:
                d = tuple(b - a for a, b in
                          zip(frac3(ms[k]["A"]), frac3(ms[k]["B"])))
                c = scalar_multiple(d, M)
                if c is None:
                    n_bad_multiple += 1
                    ok = False
                    break
                cs[k] = c
                c_total += 1
                if c != 0:
                    c_nonzero += 1
            if not ok:
                continue
            n_check_ok += 1
            dmap_hist[len(p["dmap_units"])] = \
                dmap_hist.get(len(p["dmap_units"]), 0) + 1
            is_dead = ("l1", idx) in dead
            dead_split["dead" if is_dead else "non_dead"] += 1
            per_pair.append({
                "tag": tag, "cells": p["cells"], "wall": p["wall"],
                "switcher": key, "M": [str(x) for x in M],
                "dmap": {k: str(v) for k, v in cs.items()},
                "census_dead": is_dead,
            })
    out = {
        "object": "combo-class zero-column cancelation — derived "
                  "record arithmetic over results-l176.json",
        "record_sha256_16": "34ed78f1293d3788c1d2c2bc",
        "n_combo_in_record": n_combo,
        "n_single_l1_switcher_ok": n_check_ok,
        "n_m_zero": n_m_zero,
        "n_l2_switcher": n_l2_switcher,
        "n_bad_scalar_multiple": n_bad_multiple,
        "n_maps_key_mismatch": n_maps_extra,
        "all_diffs_exact_multiples_of_M": (
            n_check_ok == n_combo
            and n_m_zero == 0 and n_l2_switcher == 0
            and n_bad_multiple == 0 and n_maps_extra == 0),
        "n_c_recovered": c_total,
        "n_c_nonzero": c_nonzero,
        "dmap_count_hist": dmap_hist,
        "switcher_census_dead_split": dead_split,
        "derived_identity": (
            "term_B - term_A == (sum_{k in dmap} w3[k] * c_k) * M "
            "with c_k == W2[k][i] exact; the record's measured term "
            "equality with M != 0 forces sum_{k in dmap} "
            "w3[k]*W2[k][i] == 0 — the exact zero output column — "
            "under the frozen subset_cells term convention"),
        "per_pair": per_pair,
    }
    with open(os.path.join(HERE, "l176-combo-verify.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"combo pairs in record: {n_combo}")
    print(f"single-l1-switcher, M!=0, all dmap diffs exact "
          f"multiples c_k*M: {n_check_ok}")
    print(f"  M==0: {n_m_zero}  l2-switcher: {n_l2_switcher}  "
          f"bad-multiple: {n_bad_multiple}  maps-key-mismatch: "
          f"{n_maps_extra}")
    print(f"c_k recovered: {c_total} (nonzero: {c_nonzero}); "
          f"dmap-count hist: {dmap_hist}")
    print(f"switcher census-dead split: {dead_split}")
    print(f"ALL CLEAN: {out['all_diffs_exact_multiples_of_M']}")


if __name__ == "__main__":
    main()
