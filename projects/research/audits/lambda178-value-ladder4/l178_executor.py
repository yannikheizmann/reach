#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ178 VALUE-LADDER-4 (unit 194, C-4) — λ172's two named follow-on
surfaces made decisive at a fourth grid point: the declared 11-value
integer grid v() = F(next(g) % 11 - 5), values {-5..5}, zero retained —
does the recurrence-line count keep rising (637 → 632 → 778 → ≥ 778?)
and does the P* ladder stay monotone (7.856 → 8.458 → 8.765 → ?),
with value(8) read BOTH ways (PRIMARY and FULLTABLE), never shopped.

Worker lane, PROVISIONAL (§28). Preregistration: the report skeleton
(audits/lambda178-value-ladder4/report.md, commit 743b11a) is BEFORE this
file's creating commit (WRITE-FIRST); the skeleton froze the declared
fourth grid (the 11-value integer grid), the bars VERBATIM, the
operationalizations (λ172's frozen §5 VERBATIM + the rise clauses), the
F2 rule (the λ172 formula carried VERBATIM, the unit conversion verified
in source — the λ165 §11.1 lesson), and the wrapper re-run protocol
(§6 — the λ172 §12.2 cost-ledger isolation lesson BINDING).

MACHINERY PROVENANCE:
  - The λ172 pipeline is carried VERBATIM: this file is a copy of
    audits/lambda172-third-grid/l172_executor.py (whose own L1/L2 stage
    bodies are the λ155 l155_lineshare.py main() stage bodies
    TRANSPECTED VERBATIM — I/O plumbing only adapted; the accounting
    primitives raw_walls, group_of, entry_bytes, fs, clean_denominator,
    load_census, P_GRID are REUSED from the λ155 module itself, loaded
    importlib-direct). λ127 Engine-1 canon_lines: loaded IMPORTLIB-DIRECT
    via l155_lineshare.load_engine with the sha256 pin asserted at load
    (18f7c247…93e91). NEVER reimplemented (the λ150 G2 lesson).
    THE PIPELINE CONTROL (stage `control`) re-runs the generalized
    pipeline on the FULL original corpus and byte-compares against the
    frozen λ155 record — any divergence is F1 = KILL.
  - The fourth-ensemble generator: l178_grid_census.py — the byte-copy
    of audits/lambda105-census-base-rate/base_rate_census.py (via the
    λ172 copy) with ONLY the declared grid expression changed
    (provenance comment + ast-diff recorded at L0; report §3/§9 —
    exactly ONE expression differs, the two constants 5→11, 2→5).
    probe_pair87.py and l78-fg-p1-verify2.py are NEVER imported
    (verified: neither module appears on any import path below).
  - λ178 NEW machinery (this lane's ONE added block, VARIANT mode only,
    appended AFTER the verbatim λ155/λ165/λ172 fields): the
    `ladder_four_grids` block — the four-point P* ladder (exact
    Fraction monotonicity comparisons) + the recurrence-count ladder +
    the R1 ≥ 778 rise clause + the value(P) grids of all four
    conventions + the value(8) sign read (BOTH readings) + the
    P*-crossing read + the two-directional carrier read (report
    §4.L2.3–4) — plus the `wrapper` stage (the §6 close re-run with the
    cost ledger ISOLATED).

EXACTNESS: exact fractions.Fraction in EVERY line key, count, byte sum,
reference count, P*, and bar decision (F3; the λ170 §11.7 rule: the
≥ 778 / ≥ 50% / ≥ 90% / ≥ 95% comparisons via exact integer
cross-multiplication, never from ≈ displays). Floats ONLY in timing
records and declared display-descriptive columns, never in a decision
path.

Stages (each run separately, outputs committed per stage):
  --stage pins    : L0 — engine sha pin, generator shas + ast-diff (vs
                    the λ105 ORIGINAL, binding, and vs the λ172 copy,
                    co-recorded) + byte-diffs, the grid-value battery
                    over the FULL declared variant universe
                    (10,000 x 14 draws).
  --stage control : F1 — the generalized pipeline on the FULL original
                    corpus; byte-compare vs the frozen λ155 record
                    (l1/l1-lines/l2, cpu_seconds excluded).
  --stage pilot   : build cohort ids 1..200 (census-records-grid11.jsonl,
                    resumable) + cost projection + the frozen F2 rule
                    (the λ172 formula VERBATIM; MINUTES against MINUTES,
                    verified in source).
  --stage cohort  : build the remaining cohort ids up to the
                    pilot-decided cohort size N (2000 or the 1000
                    fallback).
  --stage l1      : the recurrence census on the fourth ensemble.
  --stage l2      : the storage accounting + the comparison vs the
                    frozen λ155 columns + THE FOUR-POINT LADDER + the
                    bar-decision inputs.
  --stage det     : determinism re-run of l1+l2 (byte-compare, mod
                    cpu_seconds), verdict recorded.
  --stage wrapper : THE CLOSE RE-RUN WITH THE COST LEDGER ISOLATED
                    (report §6; the λ172 §12.2 dated lesson): snapshot
                    + REMOVE l178-cost.json (spent_before FRESH),
                    rebuild the 200 pilot ids into a TEMP path,
                    timing-stripped byte-compare vs the registered
                    records, F2-decision robustness re-verify, l1/l2
                    re-run byte-compare, restore, verdict recorded.
"""

import argparse
import ast
import difflib
import hashlib
import importlib.util
import json
import os
import time
from collections import Counter, defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
L155_DIR = os.path.join(ROOT, "audits", "lambda155-line-share")
L155_PY = os.path.join(L155_DIR, "l155_lineshare.py")
L165_DIR = os.path.join(ROOT, "audits", "lambda165-grid-sensitivity")
L172_DIR = os.path.join(ROOT, "audits", "lambda172-third-grid")
L105_PY = os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                       "base_rate_census.py")
L172_GEN_PY = os.path.join(L172_DIR, "l172_grid_census.py")
GEN_PY = os.path.join(HERE, "l178_grid_census.py")
GRID_RECS = os.path.join(HERE, "census-records-grid11.jsonl")
COST_LOG = os.path.join(HERE, "l178-cost.json")

ENGINE_SHA = ("18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e84"
              "c8ea20a5973e91")

# THE DECLARED FOURTH GRID (report §3, frozen at the skeleton commit):
# v() = F(next(g) % 11 - 5) — the 11-value integer grid, zero retained.
GRID_VALUES = {F(-5), F(-4), F(-3), F(-2), F(-1), F(0), F(1), F(2), F(3),
               F(4), F(5)}
GRID_VALUES_STR = ["-5", "-4", "-3", "-2", "-1", "0", "1", "2", "3", "4",
                  "5"]

COHORT_N = 2000        # the declared cohort size
FALLBACK_N = 1000      # the declared F2 fallback
PILOT_N = 200          # the declared pilot size
F2_LIMIT_CPU_MIN = F(13)   # projected_total > 13 CPU-min -> fallback

# λ172's frozen comparison columns (the third point; read-only).
PRE_L172_L1 = os.path.join(L172_DIR, "l172-grid-l1.json")
PRE_L172_L2 = os.path.join(L172_DIR, "l172-grid-l2.json")
PRE_L172_LINES = os.path.join(L172_DIR, "l172-grid-l1-lines.jsonl")


def _load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


l155 = _load_module("l155_lineshare", L155_PY)   # the frozen pipeline
gen = _load_module("l178_grid_census", GEN_PY)   # the declared copy


def log_cost(stage, cpu_seconds):
    d = {}
    if os.path.exists(COST_LOG):
        d = json.load(open(COST_LOG))
    d[stage] = cpu_seconds
    json.dump(d, open(COST_LOG, "w"), sort_keys=True, indent=1)


def total_cost_so_far():
    if not os.path.exists(COST_LOG):
        return F(0)
    d = json.load(open(COST_LOG))
    return F(str(round(sum(d.values()), 6)))


def load_records(path):
    recs = {}
    if os.path.exists(path):
        for line in open(path):
            line = line.strip()
            if line:
                r = json.loads(line)
                recs[r["net"]] = r
    return recs


def _f2_decision(spent_before, pilot_cpu, mean):
    """The λ172 F2 formula carried VERBATIM (report §2, the verbatim
    carrier): projected_full = spent_before + pilot_cpu + mean·2000 (the
    conservative form — the pilot's own 200 nets are counted both in
    pilot_cpu and inside mean·2000, so the projection over-counts, never
    under-counts); compared (projected_full / 60) > 13 — CPU-MINUTES
    against CPU-MINUTES.

    DATED λ165 PRE-REGISTERED-RUN CATCH (2026-11-22, carried from λ165
    into λ172 and here): λ165's attempt #1 compared projected_full
    (CPU-SECONDS) against the 13 CPU-MIN limit — a unit conversion
    defect caught by the frozen rule's own numbers. The unit conversion
    is verified IN SOURCE here, pre-pilot: minutes-against-minutes."""
    projected_full = (spent_before + pilot_cpu + mean * COHORT_N)
    projected_fb = (spent_before + pilot_cpu + mean * FALLBACK_N)
    f2 = (projected_full / 60) > F2_LIMIT_CPU_MIN
    decided_n = FALLBACK_N if f2 else COHORT_N
    return projected_full, projected_fb, f2, decided_n


# ======================================================================
# THE GENERALIZED λ155 PIPELINE (L1 + L2 bodies TRANSPECTED VERBATIM from
# l155_lineshare.py main() via the λ165/λ172 executors; I/O plumbing
# adapted: record source, output paths, degenerate-atom context gated to
# control mode via keys_path, merger control gated via merger_pairs;
# NOTHING else changed)
# ======================================================================

def stage_l1_pipeline(eng, recs, clean, out_json, out_lines,
                      keys_path=None):
    """VERBATIM l155_lineshare.py main() --stage l1 (l.263-368)."""
    t0 = time.process_time()
    cls = {n: l155.group_of(recs[n]["census"]["n_functional"],
                            recs[n]["census"]["flat_rich"]) for n in clean}

    net_lines = {}
    skipped = 0
    for n in clean:
        raw = l155.raw_walls(recs[n], True)
        ls, sk = eng.canon_lines(raw)
        net_lines[n] = ls
        skipped += sk
    line_nets = defaultdict(list)
    for n in clean:
        for L in net_lines[n]:
            line_nets[L].append(n)
    recur = {L: ns for L, ns in line_nets.items() if len(ns) >= 2}

    # sensitivity: all-walls reading
    aw_line_nets = defaultdict(list)
    for n in clean:
        raw = l155.raw_walls(recs[n], False)
        ls, _ = eng.canon_lines(raw)
        for L in ls:
            aw_line_nets[L].append(n)
    aw_recur = {L: ns for L, ns in aw_line_nets.items()
                if len(ns) >= 2}

    # sharing nets per class
    sharing_nets = set()
    live_sharing = set()
    for L, ns in recur.items():
        for n in ns:
            sharing_nets.add(n)
            if cls[n] in ("FLAT-RICH", "GENERIC"):
                live_sharing.add(n)
    csize = Counter(cls[n] for n in clean)
    share_by_class = Counter(cls[n] for n in sharing_nets)
    live_size = csize["FLAT-RICH"] + csize["GENERIC"]

    # shared-line class stratification
    within = Counter()
    spanning = {}
    for L, ns in recur.items():
        cs = {cls[n] for n in ns}
        if len(cs) == 1:
            within[cs.pop()] += 1
        else:
            spanning[L] = sorted(cs)

    # degenerate-atom context: denominator members of the 1,503-net top
    # fk class (control mode only — the later ensembles have no fk-key
    # universe; the field is null there, declared report §4.L2)
    if keys_path is not None:
        keys = json.load(open(keys_path))
        fkc = Counter()
        for r in keys:
            if r["func"]:
                fkc[r["func"]] += 1
        top_key, top_size = fkc.most_common(1)[0]
        top_members_clean = sorted(
            n for n in clean
            if any(k["n"] == n and k["func"] == top_key
                   for k in keys))
        top_sharing = sum(1 for n in top_members_clean
                          if n in sharing_nets)
        deg_ctx = {
            "top_key": top_key, "top_size_survivors": top_size,
            "top_members_in_denominator": len(top_members_clean),
            "top_members_sharing": top_sharing}
    else:
        deg_ctx = None
    out = {
        "denominator": len(clean),
        "skipped_nonline_total": skipped,
        "distinct_lines_all": len(line_nets),
        "total_canonical_line_slots": sum(
            len(v) for v in net_lines.values()),
        "recurrence_lines": len(recur),
        "sharing_nets": len(sharing_nets),
        "share_by_class": dict(share_by_class),
        "SYS4_sizes": dict(csize),
        "LIVE_size": live_size,
        "live_sharing_nets": len(live_sharing),
        "live_sharing_fraction": "%d/%d" % (
            len(live_sharing), live_size),
        "live_sharing_ge_1pct": (
            len(live_sharing) * 100 >= live_size),
        "shared_lines_within_class": dict(within),
        "shared_lines_spanning": {
            "%s|%s" % (l155.fs(L[0]), l155.fs(L[1])) + "|" + l155.fs(L[2]):
            v for L, v in spanning.items()},
        "sensitivity_allwalls": {
            "distinct_lines_all": len(aw_line_nets),
            "recurrence_lines": len(aw_recur)},
        "degenerate_atom_context": deg_ctx,
        "cpu_seconds": time.process_time() - t0,
    }
    # the full recurrence table (machine record)
    with open(out_lines, "w") as f:
        for L in sorted(recur, key=lambda t: (
                -len(recur[t]), t)):
            ns = recur[L]
            f.write(json.dumps({
                "line": [l155.fs(L[0]), l155.fs(L[1]), l155.fs(L[2])],
                "n_nets": len(ns),
                "nets": ns,
                "classes": sorted({cls[n] for n in ns}),
            }, sort_keys=True) + "\n")
    json.dump(out, open(out_json, "w"), sort_keys=True, indent=1)
    print(json.dumps({k: v for k, v in out.items()
                      if k != "shared_lines_spanning"},
                     sort_keys=True, indent=1))
    return out


def stage_l2_pipeline(eng, recs, clean, l1_json, out_json,
                      merger_pairs=None):
    """VERBATIM l155_lineshare.py main() --stage l2 (l.370-514); the
    merger-group control block is gated to control mode (merger_pairs is
    not None); the λ178 grid-sensitivity bar inputs + the comparison
    table + THE FOUR-POINT LADDER are appended AFTER the verbatim part
    in VARIANT mode only (merger_pairs is None)."""
    t0 = time.process_time()
    P_GRID = l155.P_GRID
    net_lines = {}
    for n in clean:
        raw = l155.raw_walls(recs[n], True)
        ls, _ = eng.canon_lines(raw)
        net_lines[n] = ls
    line_nets = defaultdict(list)
    for n in clean:
        for L in net_lines[n]:
            line_nets[L].append(n)
    recur = {L: ns for L, ns in line_nets.items() if len(ns) >= 2}
    cls = {n: l155.group_of(recs[n]["census"]["n_functional"],
                            recs[n]["census"]["flat_rich"]) for n in clean}

    # byte accounting (λ142 conventions, λ155 skeleton §4)
    ebytes = {L: l155.entry_bytes(L) for L in recur}
    bs_total = sum((len(ns) - 1) * ebytes[L]
                   for L, ns in recur.items())
    refs_total = sum(len(ns) - 1 for ns in recur.values())
    occ_total = sum(len(ns) for ns in recur.values())

    # per-class member attribution (representative = smallest net id
    # stays inline; every other occurrence is a reference attributed
    # to its own net's class)
    bs_cls = Counter()
    ref_cls = Counter()
    for L, ns in recur.items():
        e = ebytes[L]
        rep = min(ns)
        for n in ns:
            if n != rep:
                bs_cls[cls[n]] += e
                ref_cls[cls[n]] += 1

    value = {P: bs_total - P * refs_total for P in P_GRID}
    value_full = {P: bs_total - P * occ_total for P in P_GRID}
    pstar_cls = {}
    for c in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]:
        if ref_cls[c] > 0:
            pstar_cls[c] = {
                "bytes_saved": bs_cls[c], "references": ref_cls[c],
                "Pstar": "%d/%d" % (bs_cls[c], ref_cls[c]),
                "Pstar_frac": float(F(bs_cls[c], ref_cls[c])),
                "Pstar_int_floor": bs_cls[c] // ref_cls[c]}
        else:
            pstar_cls[c] = {"bytes_saved": 0, "references": 0,
                            "Pstar": None}
    live_bs = bs_cls["FLAT-RICH"] + bs_cls["GENERIC"]
    live_ref = ref_cls["FLAT-RICH"] + ref_cls["GENERIC"]
    pstar_live = ({"bytes_saved": live_bs, "references": live_ref,
                   "Pstar": "%d/%d" % (live_bs, live_ref),
                   "Pstar_frac": float(F(live_bs, live_ref)),
                   "Pstar_int_floor": live_bs // live_ref}
                  if live_ref > 0 else
                  {"bytes_saved": 0, "references": 0, "Pstar": None})
    llive_bs = live_bs + bs_cls["LOW-WALL"]
    llive_ref = live_ref + ref_cls["LOW-WALL"]
    pstar_llive = ({"bytes_saved": llive_bs, "references": llive_ref,
                    "Pstar": "%d/%d" % (llive_bs, llive_ref)}
                   if llive_ref > 0 else
                   {"bytes_saved": 0, "references": 0, "Pstar": None})

    # composition fractions (bytes-saved mass by class)
    comp = {c: (bs_cls[c], (F(bs_cls[c], bs_total)
                            if bs_total else F(0)))
            for c in ["DEGENERATE", "LOW-WALL", "FLAT-RICH", "GENERIC"]}
    e_dist = sorted(ebytes.values())
    out = {
        "recurrence_lines": len(recur),
        "bytes_saved_total": bs_total,
        "references_total": refs_total,
        "occurrences_total": occ_total,
        "value_by_P_PRIMARY": {str(P): value[P] for P in P_GRID},
        "value_by_P_FULLTABLE": {str(P): value_full[P]
                                 for P in P_GRID},
        "Pstar_corpus": {
            "Pstar": "%d/%d" % (bs_total, refs_total),
            "Pstar_int_floor": (bs_total // refs_total
                               if refs_total else None)},
        "Pstar_by_class": pstar_cls,
        "Pstar_LIVE_FR_GEN": pstar_live,
        "Pstar_Llive_nf_ge_1_secondary": pstar_llive,
        "composition_bytes_saved_by_class": {
            c: {"bytes": v[0],
                "fraction": "%d/%d" % (v[1].numerator,
                                       v[1].denominator),
                "approx": float(v[1])} for c, v in comp.items()},
        "entry_bytes_distribution": {
            "min": e_dist[0] if e_dist else None,
            "max": e_dist[-1] if e_dist else None,
            "mean": ("%d/%d" % (sum(e_dist), len(e_dist))
                     if e_dist else None)},
        "cpu_seconds": time.process_time() - t0,
    }

    # the merger-group control — CONTROL MODE ONLY (register-literal +
    # G2-spirit core, λ155 §11.4; the fourth ensemble has no merger
    # groups — the positive control here is the F1 pipeline control)
    if merger_pairs is not None:
        ctrl = {"pairs": [], "literal_full_linesharing_pairs": 0,
                "in_denominator_pairs": 0}
        for (a, b) in merger_pairs:
            ra, rb = recs.get(a), recs.get(b)
            la, _ = eng.canon_lines(l155.raw_walls(ra, True))
            lb, _ = eng.canon_lines(l155.raw_walls(rb, True))
            sa, sb = set(la), set(lb)
            in_denom = (a in set(clean)) and (b in set(clean))
            full = (sa == sb and len(sa) > 0)
            shares = len(sa & sb)
            ctrl["pairs"].append({
                "repaired": a, "stored": b,
                "repaired_flagged": ra["stratum"]["flagged"],
                "stored_flagged": rb["stratum"]["flagged"],
                "in_denominator": in_denom,
                "n_lines_repaired": len(sa), "n_lines_stored": len(sb),
                "shared_lines": shares,
                "full_line_sharing": full})
            if full:
                ctrl["literal_full_linesharing_pairs"] += 1
            if in_denom:
                ctrl["in_denominator_pairs"] += 1
        both_walled = [p for p in ctrl["pairs"]
                       if p["n_lines_repaired"] > 0
                       and p["n_lines_stored"] > 0]
        ctrl["core_pairs"] = len(both_walled)
        ctrl["core_sharing_pairs"] = sum(
            1 for p in both_walled if p["shared_lines"] >= 1)
        ctrl["core_VERDICT"] = (
            "PASS" if ctrl["core_sharing_pairs"] == ctrl["core_pairs"]
            else "FAIL-KILL")
        out["merger_control"] = ctrl

    # bar-decision inputs (λ155's own, from the l1 json — byte-identical
    # in control mode)
    l1 = json.load(open(l1_json))
    out["bar_inputs"] = {
        "live_sharing_nets": l1["live_sharing_nets"],
        "LIVE_size": l1["LIVE_size"],
        "live_ge_1pct": l1["live_sharing_ge_1pct"],
        "Pstar_LIVE_nonneg": (live_ref > 0 and F(live_bs, live_ref)
                              >= 0),
        "recurrence_lines": len(recur)}

    # ---- λ178 GRID-SENSITIVITY extras (VARIANT mode only; appended
    # AFTER the verbatim λ155 fields; exact Fractions/integers in every
    # decision; floats display-only) ----
    if merger_pairs is None:
        walled = [n for n in clean
                  if any(w.get("on_box", False)
                         for w in recs[n]["census"]["walls"])]
        nonempty = [n for n in clean if net_lines[n]]
        live_walled = [n for n in walled
                       if cls[n] in ("FLAT-RICH", "GENERIC")]
        sharing = l1["sharing_nets"]
        live_sharing = l1["live_sharing_nets"]
        distinct = l1["distinct_lines_all"]
        slots = l1["total_canonical_line_slots"]
        W = len(walled)
        LW = len(live_walled)

        # top shared lines (the discrete-grid signature comparison)
        top = []
        for L in sorted(recur, key=lambda t: (-len(recur[t]), t))[:5]:
            top.append({"line": [l155.fs(L[0]), l155.fs(L[1]),
                                  l155.fs(L[2])],
                        "n_nets": len(recur[L])})

        # the BAR-LADDER-RISE-CONTINUES clauses (register §C-4, report
        # §5 — exact integer cross-multiplication only)
        r1 = (len(recur) >= 778)
        s1 = (W > 0 and sharing * 2 >= W)
        s2 = (LW > 0 and live_sharing * 10 >= 9 * LW)
        s3 = (refs_total > 0 and bs_total >= 0)
        # the BAR-LADDER-RISE-BREAKS clauses
        b1 = (len(recur) < 778)
        a1 = (slots > 0 and distinct * 20 >= 19 * slots)
        a2 = (W == 0 or sharing * 2 < W)
        a3 = (refs_total == 0)
        out["grid_bar_inputs"] = {
            "walled_cohort": W,
            "walled_equals_canonical_nonempty": (W == len(nonempty)),
            "live_walled": LW,
            "sharing_nets": sharing,
            "live_sharing_nets": live_sharing,
            "distinct_lines": distinct,
            "total_slots": slots,
            "R1_recurrence_ge_778": r1,
            "S1_sharing_ge_half_walled": s1,
            "S2_live_sharing_ge_90pct_live_walled": s2,
            "S3_Pstar_defined_and_nonneg": s3,
            "B1_recurrence_lt_778": b1,
            "A1_distinct_ge_95pct_slots": a1,
            "A2_sharing_lt_half_walled": a2,
            "A3_Pstar_undefined": a3,
            "degenerate_denominators": {
                "walled_zero": W == 0, "live_walled_zero": LW == 0},
            "Pstar_corpus_frac_display": (
                float(F(bs_total, refs_total)) if refs_total
                else None),
            "top_shared_lines": top,
        }

        # the comparison table vs the frozen λ155 columns
        fl1 = json.load(open(os.path.join(L155_DIR, "l155-l1.json")))
        fl2 = json.load(open(os.path.join(L155_DIR, "l155-l2.json")))
        ftop = []
        with open(os.path.join(L155_DIR,
                               "l155-l1-lines.jsonl")) as f:
            for i, line in enumerate(f):
                if i >= 5:
                    break
                r = json.loads(line)
                ftop.append({"line": r["line"], "n_nets": r["n_nets"]})
        out["comparison_vs_l155"] = {
            "note": ("fourth grid (λ178 variant cohort) vs original grid "
                     "(frozen λ155 record); the riders bind both columns"),
            "denominator": [l1["denominator"], fl1["denominator"]],
            "distinct_lines": [distinct, fl1["distinct_lines_all"]],
            "recurrence_lines": [len(recur),
                                 fl1["recurrence_lines"]],
            "sharing_nets": [sharing, fl1["sharing_nets"]],
            "LIVE_size": [l1["LIVE_size"], fl1["LIVE_size"]],
            "live_sharing": [
                "%d/%d" % (live_sharing, l1["LIVE_size"]),
                fl1["live_sharing_fraction"]],
            "SYS4_sizes": [l1["SYS4_sizes"], fl1["SYS4_sizes"]],
            "total_canonical_line_slots": [
                slots, fl1["total_canonical_line_slots"]],
            "bytes_saved": [bs_total, fl2["bytes_saved_total"]],
            "references": [refs_total, fl2["references_total"]],
            "occurrences": [occ_total, fl2["occurrences_total"]],
            "value_by_P_PRIMARY": {
                str(P): [value[P], fl2["value_by_P_PRIMARY"][str(P)]]
                for P in P_GRID},
            "value_by_P_FULLTABLE": {
                str(P): [value_full[P],
                         fl2["value_by_P_FULLTABLE"][str(P)]]
                for P in P_GRID},
            "Pstar_corpus": [out["Pstar_corpus"]["Pstar"],
                             fl2["Pstar_corpus"]["Pstar"]],
            "Pstar_LIVE": [pstar_live["Pstar"],
                           fl2["Pstar_LIVE_FR_GEN"]["Pstar"]],
            "Pstar_by_class": {
                c: [pstar_cls[c]["Pstar"],
                    fl2["Pstar_by_class"][c]["Pstar"]]
                for c in ["DEGENERATE", "LOW-WALL", "FLAT-RICH",
                          "GENERIC"]},
            "composition_bytes_saved_by_class": {
                c: [out["composition_bytes_saved_by_class"][c][
                        "fraction"],
                    fl2["composition_bytes_saved_by_class"][c][
                        "fraction"]]
                for c in ["DEGENERATE", "LOW-WALL", "FLAT-RICH",
                          "GENERIC"]},
            "entry_bytes_distribution": [
                out["entry_bytes_distribution"],
                fl2["entry_bytes_distribution"]],
            "sensitivity_allwalls": [
                l1["sensitivity_allwalls"],
                fl1["sensitivity_allwalls"]],
            "top_shared_lines": [top, ftop],
        }

        # ---- λ178 FOUR-POINT LADDER (VARIANT mode only; the register's
        # decisive deliverable: all four conventions side by side, the
        # recurrence-count ladder + the ≥ 778 rise clause, the four-point
        # P* ladder (exact Fraction monotonicity), the value(8) sign
        # read BOTH readings, the P*-crossing read, the two-directional
        # carrier read; exact Fractions/integers in every decision;
        # floats display-only) ----
        gl1 = json.load(open(os.path.join(L165_DIR,
                                          "l165-grid-l1.json")))
        gl2 = json.load(open(os.path.join(L165_DIR,
                                          "l165-grid-l2.json")))
        gtop = []
        with open(os.path.join(L165_DIR,
                               "l165-grid-l1-lines.jsonl")) as f:
            for i, line in enumerate(f):
                if i >= 5:
                    break
                r = json.loads(line)
                gtop.append({"line": r["line"], "n_nets": r["n_nets"]})
        hl1 = json.load(open(PRE_L172_L1))
        hl2 = json.load(open(PRE_L172_L2))
        htop = []
        with open(PRE_L172_LINES) as f:
            for i, line in enumerate(f):
                if i >= 5:
                    break
                r = json.loads(line)
                htop.append({"line": r["line"], "n_nets": r["n_nets"]})
        pstar4 = F(bs_total, refs_total) if refs_total else None
        # the four P* points as EXACT Fractions from the frozen records
        p1 = F(*[int(x) for x in
                 fl2["Pstar_corpus"]["Pstar"].split("/")])
        p2 = F(*[int(x) for x in
                 gl2["Pstar_corpus"]["Pstar"].split("/")])
        p3 = F(*[int(x) for x in
                 hl2["Pstar_corpus"]["Pstar"].split("/")])
        mono = {
            "step2_ge_step1": p2 >= p1,
            "step3_ge_step2": p3 >= p2,
            "step4_ge_step3": ((pstar4 >= p3)
                              if pstar4 is not None else None),
        }
        mono["monotone_all4"] = (
            mono["step2_ge_step1"] and mono["step3_ge_step2"]
            and bool(mono["step4_ge_step3"]))
        # the two-directional carrier read: the predecessors' top axes
        # in THIS grid's table, and THIS grid's top axes in each
        # predecessor's recurrence table (full jsonl tables)
        def _table_mass(path):
            m = {}
            for line in open(path):
                r = json.loads(line)
                m[tuple(r["line"])] = r["n_nets"]
            return m
        m155 = _table_mass(os.path.join(L155_DIR, "l155-l1-lines.jsonl"))
        m165 = _table_mass(os.path.join(
            L165_DIR, "l165-grid-l1-lines.jsonl"))
        m172 = _table_mass(PRE_L172_LINES)
        my_mass = {tuple([l155.fs(v) for v in L]): len(recur[L])
                   for L in recur}
        carrier = []
        for t in ftop:
            ax = tuple(t["line"])
            carrier.append({
                "l155_axis": list(ax), "l155_n_nets": t["n_nets"],
                "in_fourth_grid_table": ax in my_mass,
                "n_nets_fourth_grid": my_mass.get(ax, 0)})
        my_axes_elsewhere = []
        for t in top:
            ax = tuple(t["line"])
            my_axes_elsewhere.append({
                "fourth_grid_axis": list(ax),
                "n_nets_fourth_grid": t["n_nets"],
                "n_nets_in_l155_table": m155.get(ax, 0),
                "n_nets_in_l165_table": m165.get(ax, 0),
                "n_nets_in_l172_table": m172.get(ax, 0)})
        out["ladder_four_grids"] = {
            "note": ("the four-point P* ladder + the recurrence-count "
                     "ladder + the value(P) grids of all four "
                     "conventions, every λ155 rider binding every "
                     "column: λ155 = the 5-value integer grid (frozen "
                     "record); λ165 = the 7-value quarter-grid (frozen "
                     "record); λ172 = the 9-value integer grid (frozen "
                     "record); λ178 = the 11-value integer grid (this "
                     "lane, the fourth point); λ155's frozen record "
                     "carries no walled-cohort field (its bar read was "
                     "over the LIVE size; its sharing reported over the "
                     "denominator) — the walled column below is None "
                     "there by construction, never invented"),
            "grids": ["l155 5-value integer {-2..2}",
                      "l165 7-value quarter {-3/4..3/4}",
                      "l172 9-value integer {-4..4}",
                      "l178 11-value integer {-5..5}"],
            "denominator": [fl1["denominator"], gl1["denominator"],
                            hl1["denominator"], l1["denominator"]],
            "distinct_lines": [fl1["distinct_lines_all"],
                               gl1["distinct_lines_all"],
                               hl1["distinct_lines_all"], distinct],
            "total_slots": [fl1["total_canonical_line_slots"],
                            gl1["total_canonical_line_slots"],
                            hl1["total_canonical_line_slots"], slots],
            "density_distinct_over_slots": [
                "%d/%d" % (fl1["distinct_lines_all"],
                           fl1["total_canonical_line_slots"]),
                "%d/%d" % (gl1["distinct_lines_all"],
                           gl1["total_canonical_line_slots"]),
                "%d/%d" % (hl1["distinct_lines_all"],
                           hl1["total_canonical_line_slots"]),
                "%d/%d" % (distinct, slots)],
            "recurrence_lines": [fl1["recurrence_lines"],
                                 gl1["recurrence_lines"],
                                 hl1["recurrence_lines"], len(recur)],
            "sharing_nets": [fl1["sharing_nets"],
                             gl1["sharing_nets"], hl1["sharing_nets"],
                             sharing],
            "sharing_over_denominator": [
                "%d/%d" % (fl1["sharing_nets"], fl1["denominator"]),
                "%d/%d" % (gl1["sharing_nets"], gl1["denominator"]),
                "%d/%d" % (hl1["sharing_nets"], hl1["denominator"]),
                "%d/%d" % (sharing, l1["denominator"])],
            "walled_cohort": [
                None, gl2["grid_bar_inputs"]["walled_cohort"],
                hl2["grid_bar_inputs"]["walled_cohort"], W],
            "live_size": [fl1["LIVE_size"], gl1["LIVE_size"],
                          hl1["LIVE_size"], l1["LIVE_size"]],
            "live_sharing": [fl1["live_sharing_fraction"],
                             gl1["live_sharing_fraction"],
                             hl1["live_sharing_fraction"],
                             "%d/%d" % (live_sharing,
                                        l1["LIVE_size"])],
            "SYS4_sizes": [fl1["SYS4_sizes"], gl1["SYS4_sizes"],
                           hl1["SYS4_sizes"], l1["SYS4_sizes"]],
            "bytes_saved": [fl2["bytes_saved_total"],
                            gl2["bytes_saved_total"],
                            hl2["bytes_saved_total"], bs_total],
            "references": [fl2["references_total"],
                           gl2["references_total"],
                           hl2["references_total"], refs_total],
            "occurrences": [fl2["occurrences_total"],
                            gl2["occurrences_total"],
                            hl2["occurrences_total"], occ_total],
            "e_l_distribution": [
                fl2["entry_bytes_distribution"],
                gl2["entry_bytes_distribution"],
                hl2["entry_bytes_distribution"],
                out["entry_bytes_distribution"]],
            "value_by_P_PRIMARY": {
                str(P): [fl2["value_by_P_PRIMARY"][str(P)],
                         gl2["value_by_P_PRIMARY"][str(P)],
                         hl2["value_by_P_PRIMARY"][str(P)],
                         value[P]] for P in P_GRID},
            "value_by_P_FULLTABLE": {
                str(P): [fl2["value_by_P_FULLTABLE"][str(P)],
                         gl2["value_by_P_FULLTABLE"][str(P)],
                         hl2["value_by_P_FULLTABLE"][str(P)],
                         value_full[P]] for P in P_GRID},
            "Pstar_corpus": [fl2["Pstar_corpus"]["Pstar"],
                             gl2["Pstar_corpus"]["Pstar"],
                             hl2["Pstar_corpus"]["Pstar"],
                             out["Pstar_corpus"]["Pstar"]],
            "Pstar_corpus_int_floor": [
                fl2["Pstar_corpus"]["Pstar_int_floor"],
                gl2["Pstar_corpus"]["Pstar_int_floor"],
                hl2["Pstar_corpus"]["Pstar_int_floor"],
                out["Pstar_corpus"]["Pstar_int_floor"]],
            "Pstar_LIVE": [fl2["Pstar_LIVE_FR_GEN"]["Pstar"],
                           gl2["Pstar_LIVE_FR_GEN"]["Pstar"],
                           hl2["Pstar_LIVE_FR_GEN"]["Pstar"],
                           pstar_live["Pstar"]],
            "Pstar_by_class": {
                c: [fl2["Pstar_by_class"][c]["Pstar"],
                    gl2["Pstar_by_class"][c]["Pstar"],
                    hl2["Pstar_by_class"][c]["Pstar"],
                    pstar_cls[c]["Pstar"]]
                for c in ["DEGENERATE", "LOW-WALL", "FLAT-RICH",
                          "GENERIC"]},
            "composition_bytes_saved_by_class": {
                c: [fl2["composition_bytes_saved_by_class"][c][
                        "fraction"],
                    gl2["composition_bytes_saved_by_class"][c][
                        "fraction"],
                    hl2["composition_bytes_saved_by_class"][c][
                        "fraction"],
                    out["composition_bytes_saved_by_class"][c][
                        "fraction"]]
                for c in ["DEGENERATE", "LOW-WALL", "FLAT-RICH",
                          "GENERIC"]},
            "top_shared_lines": [ftop, gtop, htop, top],
            "sensitivity_allwalls": [
                fl1["sensitivity_allwalls"],
                gl1["sensitivity_allwalls"],
                hl1["sensitivity_allwalls"],
                l1["sensitivity_allwalls"]],
            "DECISIVE_READS": {
                "recurrence_ladder_note": (
                    "the recurrence-line count ladder; the rise clause "
                    "reads the fourth point against λ172's 778 (the "
                    "family's first rise — extends or peak?)"),
                "recurrence_ladder": [fl1["recurrence_lines"],
                                      gl1["recurrence_lines"],
                                      hl1["recurrence_lines"],
                                      len(recur)],
                "R1_recurrence_ge_778": r1,
                "Pstar_ladder_note": (
                    "the four-point P* ladder; the pinned word is 8 B; "
                    "crossing read = does the fourth point sit at or "
                    "above 8 (floor 8+) or below (floor 7-); the "
                    "monotonicity reads are EXACT Fraction comparisons"),
                "Pstar_fourth_ge_word8": (
                    (pstar4 >= 8) if pstar4 is not None else None),
                "Pstar_fourth_int_floor": (
                    out["Pstar_corpus"]["Pstar_int_floor"]),
                "Pstar_monotone": mono,
                "value8_sign_ladder_PRIMARY": [
                    fl2["value_by_P_PRIMARY"]["8"],
                    gl2["value_by_P_PRIMARY"]["8"],
                    hl2["value_by_P_PRIMARY"]["8"],
                    value[8]],
                "value8_sign_ladder_FULLTABLE": [
                    fl2["value_by_P_FULLTABLE"]["8"],
                    gl2["value_by_P_FULLTABLE"]["8"],
                    hl2["value_by_P_FULLTABLE"]["8"],
                    value_full[8]],
                "value8_fourth_sign_PRIMARY": (
                    "positive" if value[8] > 0 else
                    ("negative" if value[8] < 0 else "zero")),
                "value8_fourth_sign_FULLTABLE": (
                    "positive" if value_full[8] > 0 else
                    ("negative" if value_full[8] < 0 else "zero")),
                "carrier_read": {
                    "l155_top_axes_in_fourth_grid": carrier,
                    "fourth_grid_top_axes_in_predecessors":
                        my_axes_elsewhere},
            },
        }

    json.dump(out, open(out_json, "w"), sort_keys=True, indent=1)
    print(json.dumps(out, sort_keys=True, indent=1))
    return out


# ======================================================================
# STAGES
# ======================================================================

def stage_pins():
    t0 = time.process_time()
    eng, sha = l155.load_engine()
    assert sha == ENGINE_SHA, "engine sha pin FAILED: %s" % sha
    o = open(L105_PY, "rb").read()
    g = open(GEN_PY, "rb").read()
    l172g = open(L172_GEN_PY, "rb").read()
    o_sha = hashlib.sha256(o).hexdigest()
    g_sha = hashlib.sha256(g).hexdigest()
    l172g_sha = hashlib.sha256(l172g).hexdigest()

    # byte-diffs + ast-diffs (report §9; the ONE declared grid expression;
    # the diff vs the λ105 ORIGINAL is BINDING, the diff vs the λ172 copy
    # co-recorded — the λ165→λ172→λ178 chain)
    bdiff = list(difflib.unified_diff(
        o.decode().splitlines(keepends=True),
        g.decode().splitlines(keepends=True),
        "base_rate_census.py", "l178_grid_census.py", n=1))
    bdiff_172 = list(difflib.unified_diff(
        l172g.decode().splitlines(keepends=True),
        g.decode().splitlines(keepends=True),
        "l172_grid_census.py", "l178_grid_census.py", n=1))
    do = ast.dump(ast.parse(o), indent=2).splitlines()
    dg = ast.dump(ast.parse(g), indent=2).splitlines()
    d172 = ast.dump(ast.parse(l172g), indent=2).splitlines()
    adiff = list(difflib.unified_diff(do, dg, "AST-original", "AST-l178",
                                      n=3, lineterm=""))
    adiff_172 = list(difflib.unified_diff(d172, dg, "AST-l172",
                                          "AST-l178", n=3, lineterm=""))

    # the grid-value battery over the FULL declared variant universe
    params = gen.build_params()
    hist = Counter()
    bad = 0
    total_vals = 0
    for pn in params:
        W1, b1, W2, b2, outw = pn
        for v in ([x for r in W1 for x in r] + b1
                  + [x for r in W2 for x in r] + b2 + outw):
            total_vals += 1
            if v not in GRID_VALUES:
                bad += 1
            hist[str(v)] += 1
    # also assert the ORIGINAL grid's shape is NOT reproduced (sanity:
    # the copy is not the original file, and not the λ172 copy either)
    assert o_sha != g_sha and l172g_sha != g_sha

    # proportional-collapse + negation control assertions (the λ150 G2
    # class guard, re-run through the pinned engine at this lane's L0)
    ls, sk = eng.canon_lines([(F(1), F(1), F(2)),
                              (F(2), F(2), F(4))])
    ls2, _ = eng.canon_lines([(F(-1), F(1), F(3))])
    ctrl_ok = (len(ls) == 1 and sk == 0
               and ls2[0] == (F(1), F(-1), F(-3)))

    out = {
        "engine_sha256": sha,
        "engine_sha_pin_OK": sha == ENGINE_SHA,
        "generator_original_sha256": o_sha,
        "generator_copy_sha256": g_sha,
        "generator_l172copy_sha256": l172g_sha,
        "byte_diff": bdiff,
        "byte_diff_vs_l172_copy": bdiff_172,
        "ast_diff": adiff,
        "ast_diff_vs_l172_copy": adiff_172,
        "ast_diff_line_count": len(adiff),
        "ast_diff_vs_l172_line_count": len(adiff_172),
        "grid_values_declared": GRID_VALUES_STR,
        "grid_battery_total_values": total_vals,
        "grid_battery_out_of_grid": bad,
        "grid_battery_VERDICT": "PASS" if bad == 0 else "FAIL-KILL",
        "grid_value_histogram": dict(sorted(hist.items())),
        "control_assertions_PASS": ctrl_ok,
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l178-l0.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("pins", out["cpu_seconds"])
    print(json.dumps({k: v for k, v in out.items()
                      if k not in ("byte_diff", "ast_diff",
                                   "byte_diff_vs_l172_copy",
                                   "ast_diff_vs_l172_copy")},
                     sort_keys=True, indent=1))


def stage_control():
    """F1 — the generalized pipeline on the FULL original corpus must
    reproduce the frozen λ155 record EXACTLY (cpu_seconds excluded)."""
    t0 = time.process_time()
    eng, _ = l155.load_engine()
    recs = l155.load_census()
    clean = l155.clean_denominator(recs)
    assert len(clean) == 8821, len(clean)

    c_l1 = os.path.join(HERE, "l178-control-l1.json")
    c_l1l = os.path.join(HERE, "l178-control-l1-lines.jsonl")
    c_l2 = os.path.join(HERE, "l178-control-l2.json")
    stage_l1_pipeline(eng, recs, clean, c_l1, c_l1l,
                      keys_path=l155.KEYS)
    stage_l2_pipeline(eng, recs, clean, c_l1, c_l2,
                      merger_pairs=l155.MERGER_PAIRS)

    def strip_ts(d):
        d = json.loads(json.dumps(d))
        d.pop("cpu_seconds", None)
        return d

    f_l1 = json.load(open(os.path.join(L155_DIR, "l155-l1.json")))
    f_l2 = json.load(open(os.path.join(L155_DIR, "l155-l2.json")))
    m_l1 = json.load(open(c_l1))
    m_l2 = json.load(open(c_l2))
    l1_equal = strip_ts(m_l1) == strip_ts(f_l1)
    l2_equal = strip_ts(m_l2) == strip_ts(f_l2)
    with open(c_l1l, "rb") as f:
        mine_lines = f.read()
    with open(os.path.join(L155_DIR, "l155-l1-lines.jsonl"),
              "rb") as f:
        frozen_lines = f.read()
    lines_equal = mine_lines == frozen_lines
    verdict = ("PASS" if (l1_equal and l2_equal and lines_equal)
               else "FAIL-KILL")
    out = {
        "F1_pipeline_control_VERDICT": verdict,
        "l1_json_equal_mod_cpu_seconds": l1_equal,
        "l2_json_equal_mod_cpu_seconds": l2_equal,
        "l1_lines_jsonl_byte_identical": lines_equal,
        "original_denominator": len(clean),
        "cpu_seconds": time.process_time() - t0,
    }
    if verdict != "PASS":
        # pinpoint the divergence for the record
        if not l1_equal:
            a, b = strip_ts(m_l1), strip_ts(f_l1)
            out["l1_diff_keys"] = sorted(
                k for k in set(a) | set(b) if a.get(k) != b.get(k))
        if not l2_equal:
            a, b = strip_ts(m_l2), strip_ts(f_l2)
            out["l2_diff_keys"] = sorted(
                k for k in set(a) | set(b) if a.get(k) != b.get(k))
    json.dump(out, open(os.path.join(HERE,
                                      "l178-control-verdict.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("control", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))
    if verdict != "PASS":
        raise SystemExit(3)


def _build_ids(ids, params, label, out_path=None):
    """Census-build the given variant-universe ids (frozen census_net),
    appending to census-records-grid11.jsonl (resumable, id order; the
    wrapper stage passes its own TEMP out_path — the registered records
    file is never touched there)."""
    path = out_path or GRID_RECS
    t0 = time.process_time()
    done = set(load_records(path))
    todo = [i for i in ids if i not in done]
    n_built = 0
    n_fail = 0
    n_flagged = 0
    per_net = []
    with open(path, "a") as out:
        for nid in todo:
            t1 = time.process_time()
            rec = gen.census_net(nid, params[nid - 1])
            dt = time.process_time() - t1
            per_net.append(dt)
            out.write(json.dumps(rec, sort_keys=True) + "\n")
            out.flush()
            n_built += 1
            if rec["status"] == "build_fail":
                n_fail += 1
            elif rec["stratum"]["flagged"]:
                n_flagged += 1
            if n_built % 100 == 0:
                print("[%s] built %d/%d (fails %d, flagged %d)"
                      % (label, n_built, len(todo), n_fail, n_flagged),
                      flush=True)
    cpu = time.process_time() - t0
    mean = (sum(per_net) / len(per_net)) if per_net else 0.0
    return {"label": label, "n_requested": len(ids), "n_new_built":
            n_built, "n_build_fail": n_fail, "n_flagged_ok": n_flagged,
            "mean_cpu_per_net": mean,
            "max_cpu_per_net": max(per_net) if per_net else 0.0,
            "cpu_seconds": cpu}


def stage_pilot():
    t0 = time.process_time()
    params = gen.build_params()
    r = _build_ids(list(range(1, PILOT_N + 1)), params, "pilot")
    spent_before = total_cost_so_far()
    pilot_cpu = F(str(r["cpu_seconds"]))
    mean = F(str(r["mean_cpu_per_net"]))
    # the λ172 F2 formula VERBATIM (§2's verbatim carrier; the dated
    # λ165 unit-conversion correction comment is inside _f2_decision —
    # MINUTES against MINUTES, verified in source pre-pilot)
    projected_full, projected_fb, f2, decided_n = _f2_decision(
        spent_before, pilot_cpu, mean)
    out = {
        "pilot_n": PILOT_N,
        "build": r,
        "cost_spent_before_pilot_min": str(
            spent_before / 60),
        "pilot_mean_cpu_per_net_s": str(mean),
        "projected_total_2000_cpu_min": str(projected_full / 60),
        "projected_total_1000_cpu_min": str(projected_fb / 60),
        "F2_LIMIT_CPU_MIN": str(F2_LIMIT_CPU_MIN),
        "F2_fired": f2,
        "decided_cohort_n": decided_n,
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l178-pilot.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("pilot", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def stage_cohort():
    t0 = time.process_time()
    pilot = json.load(open(os.path.join(HERE, "l178-pilot.json")))
    n = pilot["decided_cohort_n"]
    params = gen.build_params()
    r = _build_ids(list(range(1, n + 1)), params, "cohort")
    recs = load_records(GRID_RECS)
    clean = l155.clean_denominator(recs)
    out = {
        "decided_cohort_n": n,
        "F2_fired": pilot["F2_fired"],
        "build": r,
        "cohort_records_total": len(recs),
        "clean_denominator": len(clean),
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l178-cohort.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("cohort", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def stage_l1():
    eng, _ = l155.load_engine()
    recs = load_records(GRID_RECS)
    clean = l155.clean_denominator(recs)
    out = stage_l1_pipeline(
        eng, recs, clean,
        os.path.join(HERE, "l178-grid-l1.json"),
        os.path.join(HERE, "l178-grid-l1-lines.jsonl"),
        keys_path=None)
    log_cost("l1", out["cpu_seconds"])


def stage_l2():
    eng, _ = l155.load_engine()
    recs = load_records(GRID_RECS)
    clean = l155.clean_denominator(recs)
    out = stage_l2_pipeline(
        eng, recs, clean,
        os.path.join(HERE, "l178-grid-l1.json"),
        os.path.join(HERE, "l178-grid-l2.json"),
        merger_pairs=None)
    log_cost("l2", out["cpu_seconds"])


def stage_det():
    """Determinism: re-run l1+l2 into .det outputs; byte-compare mod
    cpu_seconds; the recurrence-table file byte-identical; verdict
    recorded; det files removed."""
    t0 = time.process_time()
    eng, _ = l155.load_engine()
    recs = load_records(GRID_RECS)
    clean = l155.clean_denominator(recs)
    d_l1 = os.path.join(HERE, "l178-grid-l1.det.json")
    d_l1l = os.path.join(HERE, "l178-grid-l1-lines.det.jsonl")
    d_l2 = os.path.join(HERE, "l178-grid-l2.det.json")
    stage_l1_pipeline(eng, recs, clean, d_l1, d_l1l, keys_path=None)
    stage_l2_pipeline(eng, recs, clean, d_l1, d_l2, merger_pairs=None)

    def strip_ts(p):
        d = json.load(open(p))
        d.pop("cpu_seconds", None)
        return d

    l1_ok = strip_ts(d_l1) == strip_ts(
        os.path.join(HERE, "l178-grid-l1.json"))
    l2_ok = strip_ts(d_l2) == strip_ts(
        os.path.join(HERE, "l178-grid-l2.json"))
    with open(d_l1l, "rb") as f:
        a = f.read()
    with open(os.path.join(HERE, "l178-grid-l1-lines.jsonl"),
              "rb") as f:
        b = f.read()
    lines_ok = a == b
    for p in (d_l1, d_l1l, d_l2):
        os.remove(p)
    out = {
        "l1_byte_identical_mod_cpu": l1_ok,
        "l2_byte_identical_mod_cpu": l2_ok,
        "lines_jsonl_byte_identical": lines_ok,
        "determinism_VERDICT": ("PASS" if (l1_ok and l2_ok
                                           and lines_ok)
                                else "FAIL"),
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l178-det.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("det", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def _strip_record_timing(r):
    """Remove the timing-class fields of a census record (the λ172
    take-2 timing-key convention: census.build_seconds,
    census.census_seconds — the only floats in the record)."""
    r = json.loads(json.dumps(r))
    cc = r.get("census")
    if isinstance(cc, dict):
        cc.pop("build_seconds", None)
        cc.pop("census_seconds", None)
    return r


def stage_wrapper():
    """THE CLOSE RE-RUN WITH THE COST LEDGER ISOLATED (report §6; the
    λ172 §12.2 dated lesson BINDING — the take-1 artifact must not
    recur): (a) snapshot + REMOVE l178-cost.json so the pilot's
    spent_before reads FRESH; (b) rebuild the 200 pilot ids from
    scratch into a TEMP records path (the registered
    census-records-grid11.jsonl NEVER touched); (c) timing-stripped
    byte-compare of every rebuilt record vs the registered file's
    first 200 lines; (d) recompute the F2 decision from the rebuilt
    pilot's fresh mean + FRESH spent_before — assert the decision
    matches the registered pilot record; (e) re-run l1+l2 into TEMP
    outputs, byte-compare mod cpu_seconds; (f) restore the cost ledger
    byte-exact; verdict recorded (l178-wrapper.json)."""
    t0 = time.process_time()
    W_RECS = os.path.join(HERE, "l178-wrapper-records.jsonl")
    W_L1 = os.path.join(HERE, "l178-wrapper-l1.json")
    W_L1L = os.path.join(HERE, "l178-wrapper-l1-lines.jsonl")
    W_L2 = os.path.join(HERE, "l178-wrapper-l2.json")
    for p in (W_RECS, W_L1, W_L1L, W_L2):
        if os.path.exists(p):
            os.remove(p)

    registered_pilot = json.load(open(os.path.join(HERE,
                                                    "l178-pilot.json")))

    # (a) ISOLATE THE COST LEDGER: snapshot + remove
    ledger_snapshot = None
    if os.path.exists(COST_LOG):
        ledger_snapshot = open(COST_LOG, "rb").read()
        os.remove(COST_LOG)
    fresh_spent_before = total_cost_so_far()   # F(0) — the ledger is gone

    try:
        # (b) rebuild the pilot from scratch into the TEMP path
        params = gen.build_params()
        r = _build_ids(list(range(1, PILOT_N + 1)), params,
                       "wrapper-pilot", out_path=W_RECS)
        # (c) timing-stripped byte-compare vs the registered records
        rebuilt = [json.loads(x) for x in open(W_RECS) if x.strip()]
        registered_lines = []
        with open(GRID_RECS) as f:
            for i, line in enumerate(f):
                if i >= PILOT_N:
                    break
                registered_lines.append(json.loads(line))
        n_cmp = min(len(rebuilt), len(registered_lines))
        recs_equal = (len(rebuilt) == len(registered_lines)
                      == PILOT_N) and all(
            json.dumps(_strip_record_timing(a), sort_keys=True)
            == json.dumps(_strip_record_timing(b), sort_keys=True)
            for a, b in zip(rebuilt, registered_lines))
        # (d) F2 decision from the FRESH ledger + the rebuilt pilot's
        # own fresh mean (the λ172 formula VERBATIM via _f2_decision)
        pilot_cpu = F(str(r["cpu_seconds"]))
        mean = F(str(r["mean_cpu_per_net"]))
        projected_full, projected_fb, f2, decided_n = _f2_decision(
            fresh_spent_before, pilot_cpu, mean)
        decision_matches = (
            f2 == registered_pilot["F2_fired"]
            and decided_n == registered_pilot["decided_cohort_n"])
        # (e) l1+l2 re-run into TEMP outputs, byte-compare
        eng, _ = l155.load_engine()
        recs = load_records(GRID_RECS)
        clean = l155.clean_denominator(recs)
        stage_l1_pipeline(eng, recs, clean, W_L1, W_L1L, keys_path=None)
        stage_l2_pipeline(eng, recs, clean, W_L1, W_L2,
                          merger_pairs=None)

        def strip_ts(p):
            d = json.load(open(p))
            d.pop("cpu_seconds", None)
            return d

        l1_ok = strip_ts(W_L1) == strip_ts(
            os.path.join(HERE, "l178-grid-l1.json"))
        l2_ok = strip_ts(W_L2) == strip_ts(
            os.path.join(HERE, "l178-grid-l2.json"))
        with open(W_L1L, "rb") as f:
            wl = f.read()
        with open(os.path.join(HERE, "l178-grid-l1-lines.jsonl"),
                  "rb") as f:
            rl = f.read()
        lines_ok = wl == rl
    finally:
        # (f) restore the cost ledger byte-exact + remove the temp files
        if ledger_snapshot is not None:
            open(COST_LOG, "wb").write(ledger_snapshot)
        for p in (W_RECS, W_L1, W_L1L, W_L2):
            if os.path.exists(p):
                os.remove(p)

    verdict = ("PASS" if (recs_equal and decision_matches
                          and l1_ok and l2_ok and lines_ok
                          and fresh_spent_before == 0)
               else "DIVERGENCE-REPORTED")
    out = {
        "wrapper_re-run_note": ("the λ172 §12.2 cost-ledger isolation "
                                "lesson BINDING: the cost ledger was "
                                "SNAPSHOTTED + REMOVED before the "
                                "re-run so spent_before reads FRESH "
                                "(0) — the take-1 artifact class "
                                "directly re-tested; the pilot-scale "
                                "rebuild is the declared cost-bounded "
                                "descope of the λ172 take-2 full-"
                                "rebuild idiom (report §6)"),
        "cost_ledger_isolated": ledger_snapshot is not None,
        "fresh_spent_before_min": str(fresh_spent_before / 60),
        "pilot_records_rebuilt": len(rebuilt),
        "pilot_records_compared": n_cmp,
        "pilot_records_equal_mod_timing": recs_equal,
        "wrapper_pilot_mean_cpu_per_net_s": str(mean),
        "wrapper_projected_total_2000_cpu_min": str(projected_full / 60),
        "wrapper_F2_fired": f2,
        "wrapper_decided_cohort_n": decided_n,
        "registered_F2_fired": registered_pilot["F2_fired"],
        "registered_decided_cohort_n":
            registered_pilot["decided_cohort_n"],
        "F2_decision_matches_registered": decision_matches,
        "l1_byte_identical_mod_cpu": l1_ok,
        "l2_byte_identical_mod_cpu": l2_ok,
        "lines_jsonl_byte_identical": lines_ok,
        "wrapper_VERDICT": verdict,
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l178-wrapper.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("wrapper", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True,
                    choices=["pins", "control", "pilot", "cohort",
                             "l1", "l2", "det", "wrapper"])
    args = ap.parse_args()
    {"pins": stage_pins, "control": stage_control,
     "pilot": stage_pilot, "cohort": stage_cohort,
     "l1": stage_l1, "l2": stage_l2, "det": stage_det,
     "wrapper": stage_wrapper,
     }[args.stage]()


if __name__ == "__main__":
    main()
