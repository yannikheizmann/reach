#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ181 VALUE-LADDER-4B (unit 197, W13-B) — the 11-value grid's remaining
ids 1001..2000 built + the recurrence count read at the MATCHED 2,000-net
scale (the COMBINED cohort = λ178's 1,000 registered records joined
byte-exact, never re-measured, + this lane's 1,000 new ones) — settles
λ178 §13.3's named cohort-size confound: does the raw count at matched
scale sit ≥ 778 (BAR-COUNT-RESOLVES-UP) or < 778 (BAR-COUNT-PEAK-
CONFIRMED)? Read BOTH ways, never shopped.

Worker lane, PROVISIONAL (§28). Preregistration: the report skeleton
(audits/lambda181-value-ladder4b/report.md, commit 99f674c, PUSHED) is
BEFORE this file's creating commit (WRITE-FIRST); the skeleton froze the
scope (ids 1001..2000, the same id-generation convention, the combined
2,000-net PRIMARY read + the SECONDARY per-half co-report), the bars
VERBATIM, the §5 operationalizations (λ178's frozen collapse set + the
matched-scale clauses + the pre-committed graded middle), the F1 join
integrity control (two legs, divergence KILL), the not-applied F2 formula
(declared scope; this lane's own §4.L1.1 cost gate vs the ≤ 15 CPU-min
ceiling instead), and the wrapper re-run protocol with the cost ledger
ISOLATED (the λ172 §12.2 dated lesson, twice-confirmed λ178/λ177).

MACHINERY PROVENANCE (the pinned λ178 machinery REUSED importlib-direct,
NEVER reimplemented, NEVER transcribed):
  - l178_executor.py (loaded whole): stage_l1_pipeline / stage_l2_pipeline
    (the λ155 L1/L2 stage bodies VERBATIM via the λ165/λ172/λ178 chain;
    the accounting primitives reused from l155_lineshare.py itself), 
    _build_ids (the resumable census-build route), load_records,
    _strip_record_timing, GRID_VALUES, ENGINE_SHA, _load_module.
  - l178_grid_census.py (loaded at l178_executor import): the pinned
    11-value generator — sha256 re-hashed at L0 == 179f9eec…73b2fbb
    (byte-exact vs the λ178-registered pin); the ast-diff vs the λ105
    ORIGINAL and vs the λ172 copy re-recorded at L0 (exactly the ONE
    declared grid expression, byte-equal to λ178's registered diff).
  - λ127 Engine-1 cellcensus.py: loaded importlib-direct via
    l155_lineshare.load_engine, sha256 asserted at load (18f7c247…93e91).
  - THIS LANE'S ONE SAFETY INVARIANT, asserted in source: this lane's
    builds write ONLY to census-records-grid11b.jsonl (NEW_RECS) or the
    wrapper's TEMP path — both asserted != l178_executor.GRID_RECS (the
    frozen λ178 records file, read-only, never appended, never rewritten).
    This lane's log_cost writes ONLY to l181-cost.json (this directory);
    l178_executor's own log_cost (which writes λ178's ledger) is NEVER
    called.
  - probe_pair87.py and l78-fg-p1-verify2.py are NEVER imported (verified:
    neither module appears on any import path below).

EXACTNESS: exact fractions.Fraction in EVERY count, byte sum, reference
count, P*, cost-gate projection, and bar decision (F3; the λ170 §11.7
rule: the ≥ 778 / ≥ 50% / ≥ 90% / ≥ 95% comparisons via exact integer
cross-multiplication inside the reused pipeline, never from ≈ displays).
Floats ONLY in timing records and declared display-descriptive columns,
never in a decision path.

Stages (each run separately under nice 19, outputs committed per stage):
  --stage pins    : L0 — engine/generator/machinery pins + the ast-diff
                    re-record + the new-ids grid battery + the frozen-
                    substrate sha re-pins + THE PIPELINE CONTROL (the
                    reused L1/L2 machinery on the frozen λ178 1,000-net
                    subset must reproduce the frozen l178-grid-l1/l2
                    columns byte-exactly mod cpu_seconds — the machinery
                    leg of F1, run BEFORE any build spend).
  --stage pilot   : build the 200 NEW pilot ids 1001..1200 (resumable) +
                    the rate CONFIRMED vs the λ178 precedent + the honest
                    all-in projection + the declared §4.L1.1 cost gate
                    (the F2 formula NOT applied; the gate decides the
                    cohort prefix, expected 2000).
  --stage cohort  : build the remaining new ids up to the gate-decided
                    prefix; the new-half flagged/ok split reported.
  --stage join    : F1 BOTH LEGS on the assembled combined file — LEG A
                    the first 1,000 lines byte-identical to the frozen
                    λ178 records; LEG B the L1/L2 re-run on the combined
                    file's λ178 subset byte-identical to the frozen
                    l178-grid-l1/l2.json mod cpu_seconds + the recurrence
                    jsonl byte-identical. Divergence = KILL.
  --stage l1      : the recurrence census on the COMBINED cohort.
  --stage l2      : the storage accounting + the ladder_four_grids block
                    (the reused machinery; the combined point as the
                    matched-scale fourth column) — the bar inputs.
  --stage secondary: the SECONDARY per-half run (the new 1,000 alone) +
                    the cross-halves decomposition (both/first-only/
                    new-only recurrence lines). Never gating.
  --stage det     : determinism re-run of l1+l2 (byte-compare, mod
                    cpu_seconds), verdict recorded.
  --stage wrapper : THE CLOSE RE-RUN WITH THE COST LEDGER ISOLATED
                    (§6): snapshot + REMOVE l181-cost.json (sha
                    recorded) -> rebuild the 200 new pilot ids into a
                    TEMP path -> timing-stripped byte-compare vs the
                    registered new-records file's first 200 lines ->
                    l1/l2 re-run byte-compare on the combined cohort ->
                    restore the ledger BYTE-EXACT (sha asserted) ->
                    append the wrapper cost after the restore. Verdict
                    REQUIRED (never prose-only).
"""

import argparse
import hashlib
import json
import os
import time
from collections import Counter
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
L178_DIR = os.path.join(ROOT, "audits", "lambda178-value-ladder4")
L178_EXEC_PY = os.path.join(L178_DIR, "l178_executor.py")
L178_RECS = os.path.join(L178_DIR, "census-records-grid11.jsonl")
L178_L1 = os.path.join(L178_DIR, "l178-grid-l1.json")
L178_L1L = os.path.join(L178_DIR, "l178-grid-l1-lines.jsonl")
L178_L2 = os.path.join(L178_DIR, "l178-grid-l2.json")
L178_L0 = os.path.join(L178_DIR, "l178-l0.json")

NEW_RECS = os.path.join(HERE, "census-records-grid11b.jsonl")
COMB_RECS = os.path.join(HERE, "l181-combined-records.jsonl")
COST_LOG = os.path.join(HERE, "l181-cost.json")

# the frozen λ178 substrates, re-hashed first-hand at this lane's skeleton
# (report §0/§4.L0.3 — the byte-exact re-pin targets)
SUBSTRATE_SHAS = {
    "census-records-grid11.jsonl":
        "9abdcf2e54aa4347d2f2eb03960c25b048b5e711091561edc46be5a3b2e6745b",
    "l178-grid-l1.json":
        "8e360e7908ee548c3c19d673c614d65756544ab4ad3544cae944e1c20ee35409",
    "l178-grid-l1-lines.jsonl":
        "cea3f1e0871059ed43b7d495b97194c1413b299b458df5924a591e3e7027dd17",
    "l178-grid-l2.json":
        "37181152f70acd8b6d22fbd130f0032320a3673f3f672d3f4373a476d1e28bc7",
    "l178-l0.json":
        "4cb2a65526181b95cfadddcc2ba9a60a715133eb5bf9ae9c00417d21f9e60212",
}

PILOT_NEW_N = 200          # pilot = the first 200 NEW ids (1001..1200)
NEW_FIRST_ID = 1001
DECLARED_LAST_ID = 2000    # the declared scope's last new id
CEILING_CPU_S = F(900)     # the ≤ 15 CPU-min all-in ceiling, in CPU-s


def _load_module(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


l178e = _load_module("l178_executor", L178_EXEC_PY)
l155 = l178e.l155
gen = l178e.gen

# THE SAFETY INVARIANT (report §0 item 3): this lane's writes never touch
# the frozen λ178 records file; asserted at import, re-asserted at every
# build call.
assert NEW_RECS != l178e.GRID_RECS
assert COMB_RECS != l178e.GRID_RECS
assert os.path.abspath(NEW_RECS).startswith(HERE)
assert os.path.abspath(COMB_RECS).startswith(HERE)


def log_cost(stage, cpu_seconds):
    """This lane's OWN cost ledger — writes ONLY l181-cost.json (this
    directory); l178_executor.log_cost (λ178's ledger) is NEVER called."""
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


def _sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def _strip_ts_dict(p):
    d = json.load(open(p))
    d.pop("cpu_seconds", None)
    return d


def _build_new_ids(ids, label, out_path):
    """The frozen census-build route (l178_executor._build_ids) with the
    out_path FORCED to this lane's own records file — the frozen λ178
    records path can never be written through this wrapper."""
    assert os.path.abspath(out_path).startswith(HERE), out_path
    assert out_path != l178e.GRID_RECS
    params = gen.build_params()
    return l178e._build_ids(ids, params, label, out_path=out_path)


def _run_l1l2(eng, recs, clean, tag, subdir=HERE):
    """The reused pipeline on the given cohort; returns (l1_path,
    l1l_path, l2_path)."""
    p1 = os.path.join(subdir, tag + "-l1.json")
    p1l = os.path.join(subdir, tag + "-l1-lines.jsonl")
    p2 = os.path.join(subdir, tag + "-l2.json")
    l178e.stage_l1_pipeline(eng, recs, clean, p1, p1l, keys_path=None)
    l178e.stage_l2_pipeline(eng, recs, clean, p1, p2, merger_pairs=None)
    return p1, p1l, p2


def _compare_l1l2_vs_frozen(mine, frozen):
    """Byte-compare a produced l1/l1-lines/l2 triple against a frozen
    triple, mod cpu_seconds (the timing-record convention)."""
    l1_ok = _strip_ts_dict(mine[0]) == _strip_ts_dict(frozen[0])
    l2_ok = _strip_ts_dict(mine[2]) == _strip_ts_dict(frozen[2])
    with open(mine[1], "rb") as f:
        a = f.read()
    with open(frozen[1], "rb") as f:
        b = f.read()
    lines_ok = a == b
    return l1_ok, l2_ok, lines_ok


# ======================================================================
# STAGES
# ======================================================================

def stage_pins():
    """L0 — the pins + the ast-diff re-record + the new-ids grid battery +
    the frozen-substrate re-pins + THE PIPELINE CONTROL (the machinery
    leg of F1, on the frozen λ178 subset, BEFORE any build spend)."""
    t0 = time.process_time()
    eng, sha = l155.load_engine()
    assert sha == l178e.ENGINE_SHA, "engine sha pin FAILED: %s" % sha

    # generator shas re-hashed, asserted byte-exact vs the λ178-registered
    # pins (l178-l0.json — itself re-pinned by sha below)
    l178_l0 = json.load(open(L178_L0))
    o_sha = _sha(l178e.L105_PY)
    g178_sha = _sha(l178e.GEN_PY)
    g172_sha = _sha(l178e.L172_GEN_PY)
    assert o_sha == l178_l0["generator_original_sha256"]
    assert g172_sha == l178_l0["generator_l172copy_sha256"]
    assert g178_sha == l178_l0["generator_copy_sha256"]

    # the ast-diff re-record: exactly the ONE declared grid expression,
    # byte-equal to λ178's registered diffs (both directions)
    import ast
    import difflib
    o = open(l178e.L105_PY).read()
    g = open(l178e.GEN_PY).read()
    g172 = open(l178e.L172_GEN_PY).read()
    do = ast.dump(ast.parse(o), indent=2).splitlines()
    dg = ast.dump(ast.parse(g), indent=2).splitlines()
    d172 = ast.dump(ast.parse(g172), indent=2).splitlines()
    # DATED BRING-UP CATCH (recorded never silent, the λ176/λ177 idiom):
    # the first pins invocation compared MY diff labels ('AST-l181')
    # against λ178's registered record and FAILED its own gate (exit 3) —
    # the ONLY differing line was the diff HEADER label; all 14
    # substantive lines were byte-identical (the ONE declared grid
    # expression). The comparand files ARE λ178's unchanged generator
    # pair, so the byte-exact re-pin uses λ178's registered labels
    # ('AST-original'/'AST-l178', 'AST-l172'/'AST-l178') — the honest
    # target: this lane re-produces the registered ast-diff BYTE-EXACTLY
    # because the generator is UNCHANGED.
    adiff = list(difflib.unified_diff(do, dg, "AST-original", "AST-l178",
                                       n=3, lineterm=""))
    adiff_172 = list(difflib.unified_diff(d172, dg, "AST-l172",
                                           "AST-l178", n=3, lineterm=""))
    ast_ok = (adiff == l178_l0["ast_diff"]
              and adiff_172 == l178_l0["ast_diff_vs_l172_copy"])

    # the frozen-substrate re-pins (the skeleton's first-hand shas)
    sub_ok = {name: _sha(os.path.join(L178_DIR, name)) == want
              for name, want in SUBSTRATE_SHAS.items()}

    # the new-ids grid battery: every parameter draw of ids 1001..2000
    # lies in the declared 11-value set
    params = gen.build_params()
    hist = Counter()
    bad = 0
    total_vals = 0
    for nid in range(NEW_FIRST_ID, DECLARED_LAST_ID + 1):
        W1, b1, W2, b2, outw = params[nid - 1]
        for v in ([x for r in W1 for x in r] + b1
                  + [x for r in W2 for x in r] + b2 + outw):
            total_vals += 1
            if v not in l178e.GRID_VALUES:
                bad += 1
            hist[str(v)] += 1

    # THE PIPELINE CONTROL (the F1 machinery leg): the reused L1/L2 on the
    # frozen λ178 1,000-net subset must reproduce the frozen columns
    # byte-exactly mod cpu_seconds (the join leg re-runs on the combined
    # file after the build)
    recs = l178e.load_records(L178_RECS)
    clean = l155.clean_denominator(recs)
    assert len(clean) == 942, len(clean)
    tmp = os.path.join(HERE, "l181-pins-control")
    os.makedirs(tmp, exist_ok=True)
    m = _run_l1l2(eng, recs, clean, "pins-control", subdir=tmp)
    f = (L178_L1, L178_L1L, L178_L2)
    l1_ok, l2_ok, lines_ok = _compare_l1l2_vs_frozen(m, f)
    import shutil
    shutil.rmtree(tmp)
    control_verdict = ("PASS" if (l1_ok and l2_ok and lines_ok)
                       else "FAIL-KILL")

    out = {
        "engine_sha256": sha,
        "engine_sha_pin_OK": sha == l178e.ENGINE_SHA,
        "generator_original_sha256": o_sha,
        "generator_l178copy_sha256": g178_sha,
        "generator_l172copy_sha256": g172_sha,
        "generator_shas_match_l178_registered": (
            o_sha == l178_l0["generator_original_sha256"]
            and g172_sha == l178_l0["generator_l172copy_sha256"]
            and g178_sha == l178_l0["generator_copy_sha256"]),
        "ast_diff_reproduces_l178_registered": ast_ok,
        "ast_diff_bringup_note": ("the first pins invocation FAILED its "
                                  "own gate (exit 3) on a diff-HEADER-"
                                  "label mismatch ('AST-l181' vs the "
                                  "registered 'AST-l178'); all 14 "
                                  "substantive lines were byte-identical "
                                  "(the ONE declared grid expression); "
                                  "fixed to the registered labels — the "
                                  "byte-exact re-pin is the point: the "
                                  "generator is UNCHANGED; the two "
                                  "failed invocations' ≈ 0.67 CPU-s "
                                  "charged honestly in this ledger's "
                                  "pins_bringup_failed_runs key"),
        "ast_diff_line_count": len(adiff),
        "ast_diff_vs_l172_line_count": len(adiff_172),
        "frozen_substrate_sha_repins": sub_ok,
        "frozen_substrates_all_OK": all(sub_ok.values()),
        "newids_grid_battery_total_values": total_vals,
        "newids_grid_battery_out_of_grid": bad,
        "newids_grid_battery_VERDICT": (
            "PASS" if bad == 0 else "FAIL-KILL"),
        "newids_grid_value_histogram": dict(sorted(hist.items())),
        "pipeline_control_on_frozen_subset": {
            "VERDICT": control_verdict,
            "l1_equal_mod_cpu_seconds": l1_ok,
            "l2_equal_mod_cpu_seconds": l2_ok,
            "lines_jsonl_byte_identical": lines_ok,
            "note": ("the reused l178_executor L1/L2 machinery on the "
                     "frozen λ178 1,000-net subset reproduces the frozen "
                     "columns byte-exactly — the machinery leg of F1, "
                     "run BEFORE any build spend; the join leg re-runs "
                     "on the combined file after the build"),
        },
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l181-l0.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("pins", out["cpu_seconds"])
    print(json.dumps({k: v for k, v in out.items()
                      if k not in ("newids_grid_value_histogram",)},
                     sort_keys=True, indent=1))
    if (control_verdict != "PASS" or bad > 0 or not ast_ok
            or not all(sub_ok.values())):
        raise SystemExit(3)


def stage_pilot():
    """The 200 NEW pilot ids (1001..1200) + the rate CONFIRMED vs the
    λ178 precedent + the honest all-in projection + the declared §4.L1.1
    cost gate (the F2 formula NOT applied — this lane's own gate vs the
    ≤ 15 CPU-min ceiling)."""
    t0 = time.process_time()
    ids = list(range(NEW_FIRST_ID, NEW_FIRST_ID + PILOT_NEW_N))
    r = _build_new_ids(ids, "pilot-new", NEW_RECS)
    spent_before = total_cost_so_far()
    pilot_cpu = F(str(r["cpu_seconds"]))
    mean = F(str(r["mean_cpu_per_net"]))
    remaining_new = F(DECLARED_LAST_ID + 1 - NEW_FIRST_ID - PILOT_NEW_N)
    wrapper_est = pilot_cpu          # the 200-id rebuild precedent
    overhead_est = F(2)              # l1/l2/secondary/det, the λ178 scale
    projected_all_in = (spent_before + pilot_cpu + mean * remaining_new
                        + wrapper_est + overhead_est)
    gate_fires = projected_all_in > CEILING_CPU_S
    if gate_fires:
        # the declared descope: the largest new-id prefix keeping the
        # projected all-in ≤ the ceiling (report §4.L1.1) — recorded,
        # never silent; expected NOT to fire
        budget = (CEILING_CPU_S - spent_before - pilot_cpu
                  - wrapper_est - overhead_est)
        n_affordable = int(budget / mean) + PILOT_NEW_N
        decided_last_id = NEW_FIRST_ID - 1 + n_affordable
    else:
        decided_last_id = DECLARED_LAST_ID
    l178_pilot = json.load(open(os.path.join(L178_DIR, "l178-pilot.json")))
    l178_mean = F(l178_pilot["pilot_mean_cpu_per_net_s"])
    rate_confirmed = (mean <= l178_mean * F(5, 4))  # within 1.25x precedent
    out = {
        "pilot_ids": [NEW_FIRST_ID, NEW_FIRST_ID + PILOT_NEW_N - 1],
        "build": r,
        "cost_spent_before_pilot_s": str(spent_before),
        "pilot_mean_cpu_per_net_s": str(mean),
        "l178_pilot_mean_precedent_s": str(l178_mean),
        "rate_within_1p25x_precedent": rate_confirmed,
        "remaining_new_ids": int(remaining_new),
        "projected_all_in_cpu_s": str(projected_all_in),
        "projected_all_in_cpu_min_display":
            float(projected_all_in / 60),
        "CEILING_CPU_MIN": 15,
        "cost_gate_fired": gate_fires,
        "decided_last_new_id": decided_last_id,
        "gate_note": ("this lane's OWN declared cost gate (report "
                      "§4.L1.1) — the λ178 F2 formula is NOT applied "
                      "(declared scope: ids 1001..2000 is λ178's own "
                      "declared second half); the gate only descopes "
                      "the build prefix if the honest all-in projection "
                      "breaches the ≤ 15 CPU-min ceiling"),
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l181-pilot.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("pilot", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def stage_cohort():
    """Build the remaining new ids up to the gate-decided last id; the
    new-half flagged/ok split reported."""
    t0 = time.process_time()
    pilot = json.load(open(os.path.join(HERE, "l181-pilot.json")))
    last = pilot["decided_last_new_id"]
    ids = list(range(NEW_FIRST_ID, last + 1))
    r = _build_new_ids(ids, "cohort-new", NEW_RECS)
    recs = l178e.load_records(NEW_RECS)
    clean = l155.clean_denominator(recs)
    out = {
        "decided_last_new_id": last,
        "cost_gate_fired": pilot["cost_gate_fired"],
        "build": r,
        "newhalf_records_total": len(recs),
        "newhalf_clean_denominator": len(clean),
        "newhalf_ids_sorted_unique": (
            sorted(recs.keys()) == list(range(NEW_FIRST_ID, last + 1))),
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l181-cohort.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("cohort", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def stage_join():
    """F1 — THE JOIN INTEGRITY CONTROL, both legs, on the assembled
    combined file. LEG A: the first 1,000 lines byte-identical to the
    frozen λ178 records. LEG B: the reused L1/L2 on the combined file's
    λ178 subset (ids 1..1000) byte-identical to the frozen l178-grid
    columns mod cpu_seconds + the recurrence jsonl byte-identical.
    Divergence = KILL."""
    t0 = time.process_time()
    frozen_bytes = open(L178_RECS, "rb").read()
    new_bytes = open(NEW_RECS, "rb").read()
    with open(COMB_RECS, "wb") as f:
        f.write(frozen_bytes)
        f.write(new_bytes)
    comb_bytes = open(COMB_RECS, "rb").read()
    # LEG A: the combined file's first 1,000 lines == the frozen bytes
    legA = comb_bytes.startswith(frozen_bytes) and comb_bytes[
        len(frozen_bytes):] == new_bytes
    # LEG B: the pipeline on the combined file's λ178 subset
    eng, _ = l155.load_engine()
    recs = l178e.load_records(COMB_RECS)
    subset = {n: recs[n] for n in recs if n <= 1000}
    clean = l155.clean_denominator(subset)
    assert len(clean) == 942, len(clean)
    tmp = os.path.join(HERE, "l181-join-tmp")
    os.makedirs(tmp, exist_ok=True)
    m = _run_l1l2(eng, subset, clean, "join-subset", subdir=tmp)
    f = (L178_L1, L178_L1L, L178_L2)
    l1_ok, l2_ok, lines_ok = _compare_l1l2_vs_frozen(m, f)
    import shutil
    shutil.rmtree(tmp)
    legB = l1_ok and l2_ok and lines_ok
    verdict = "PASS" if (legA and legB) else "FAIL-KILL"
    out = {
        "F1_join_integrity_VERDICT": verdict,
        "LEG_A_combined_first_1000_lines_byte_identical": legA,
        "LEG_B_subset_l1_equal_mod_cpu": l1_ok,
        "LEG_B_subset_l2_equal_mod_cpu": l2_ok,
        "LEG_B_subset_lines_jsonl_byte_identical": lines_ok,
        "combined_records_total": len(recs),
        "combined_ids_sorted_unique": (
            sorted(recs.keys()) == list(range(1, 2001))),
        "frozen_records_sha256": hashlib.sha256(frozen_bytes).hexdigest(),
        "combined_file_sha256": _sha(COMB_RECS),
        "note": ("F1 the join integrity control (report §2/§4.L0.4): the "
                 "combined cohort's λ178 half is byte-exact AND the "
                 "reused pipeline re-reads the frozen 1,000-net columns "
                 "byte-exactly as a subset — the grid, never the join, "
                 "carries every measured difference below"),
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l181-f1.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("join", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))
    if verdict != "PASS":
        raise SystemExit(3)


def stage_l1():
    eng, _ = l155.load_engine()
    recs = l178e.load_records(COMB_RECS)
    clean = l155.clean_denominator(recs)
    out = l178e.stage_l1_pipeline(
        eng, recs, clean,
        os.path.join(HERE, "l181-grid-l1.json"),
        os.path.join(HERE, "l181-grid-l1-lines.jsonl"),
        keys_path=None)
    log_cost("l1", out["cpu_seconds"])


def stage_l2():
    eng, _ = l155.load_engine()
    recs = l178e.load_records(COMB_RECS)
    clean = l155.clean_denominator(recs)
    out = l178e.stage_l2_pipeline(
        eng, recs, clean,
        os.path.join(HERE, "l181-grid-l1.json"),
        os.path.join(HERE, "l181-grid-l2.json"),
        merger_pairs=None)
    log_cost("l2", out["cpu_seconds"])


def stage_secondary():
    """The SECONDARY per-half run (the new 1,000 alone — never gating) +
    the cross-halves decomposition of the combined recurrence table
    (both-halves / first-only / new-only lines)."""
    t0 = time.process_time()
    eng, _ = l155.load_engine()
    recs = l178e.load_records(NEW_RECS)
    clean = l155.clean_denominator(recs)
    _run_l1l2(eng, recs, clean, "l181-newhalf")

    # the cross-halves decomposition over the COMBINED recurrence table
    both = 0
    first_only = 0
    new_only = 0
    newhalf_lines_in_firsthalf_table = 0
    firsthalf_lines = set()
    with open(L178_L1L) as f:
        for line in f:
            firsthalf_lines.add(tuple(json.loads(line)["line"]))
    with open(os.path.join(HERE, "l181-grid-l1-lines.jsonl")) as f:
        for line in f:
            r = json.loads(line)
            in_first = any(n <= 1000 for n in r["nets"])
            in_new = any(n >= 1001 for n in r["nets"])
            if in_first and in_new:
                both += 1
            elif in_first:
                first_only += 1
            else:
                new_only += 1
    with open(os.path.join(HERE, "l181-newhalf-l1-lines.jsonl")) as f:
        for line in f:
            r = json.loads(line)
            if tuple(r["line"]) in firsthalf_lines:
                newhalf_lines_in_firsthalf_table += 1
    l1c = json.load(open(os.path.join(HERE, "l181-grid-l1.json")))
    l1n = json.load(open(os.path.join(HERE, "l181-newhalf-l1.json")))
    out = {
        "SECONDARY_note": ("the new 1,000 records ALONE + the cross-"
                           "halves decomposition — SECONDARY, never "
                           "gating; the bars read on the COMBINED "
                           "cohort only (report §3 item 3)"),
        "newhalf_clean_denominator": l1n["denominator"],
        "newhalf_recurrence_lines": l1n["recurrence_lines"],
        "newhalf_distinct_lines": l1n["distinct_lines_all"],
        "newhalf_slots": l1n["total_canonical_line_slots"],
        "combined_recurrence_lines": l1c["recurrence_lines"],
        "cross_halves_decomposition": {
            "both_halves": both,
            "first_half_only": first_only,
            "new_half_only": new_only,
            "sum_equals_combined": (
                both + first_only + new_only
                == l1c["recurrence_lines"]),
        },
        "newhalf_recur_lines_also_in_firsthalf_table":
            newhalf_lines_in_firsthalf_table,
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l181-secondary.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("secondary", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def stage_det():
    """Determinism: re-run l1+l2 (combined) into .det outputs; byte-compare
    mod cpu_seconds; the recurrence-table file byte-identical; verdict
    recorded; det files removed."""
    t0 = time.process_time()
    eng, _ = l155.load_engine()
    recs = l178e.load_records(COMB_RECS)
    clean = l155.clean_denominator(recs)
    tmp = os.path.join(HERE, "l181-det-tmp")
    os.makedirs(tmp, exist_ok=True)
    m = _run_l1l2(eng, recs, clean, "det", subdir=tmp)
    f = (os.path.join(HERE, "l181-grid-l1.json"),
         os.path.join(HERE, "l181-grid-l1-lines.jsonl"),
         os.path.join(HERE, "l181-grid-l2.json"))
    l1_ok, l2_ok, lines_ok = _compare_l1l2_vs_frozen(m, f)
    import shutil
    shutil.rmtree(tmp)
    out = {
        "l1_byte_identical_mod_cpu": l1_ok,
        "l2_byte_identical_mod_cpu": l2_ok,
        "lines_jsonl_byte_identical": lines_ok,
        "determinism_VERDICT": ("PASS" if (l1_ok and l2_ok and lines_ok)
                                 else "FAIL"),
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l181-det.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("det", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def stage_wrapper():
    """THE CLOSE RE-RUN WITH THE COST LEDGER ISOLATED (report §6): (a)
    snapshot + REMOVE l181-cost.json (sha recorded) so any cost read is
    FRESH; (b) rebuild the 200 new pilot ids (1001..1200) from scratch
    into a TEMP path (the registered census-records-grid11b.jsonl NEVER
    touched; the frozen λ178 files NEVER touched); (c) timing-stripped
    byte-compare vs the registered new-records file's first 200 lines;
    (d) l1/l2 re-run on the COMBINED cohort into TEMP outputs,
    byte-compare mod cpu_seconds; (e) restore the cost ledger BYTE-EXACT
    (sha asserted), the wrapper cost appended after the restore; verdict
    recorded (never prose-only)."""
    t0 = time.process_time()
    W_RECS = os.path.join(HERE, "l181-wrapper-records.jsonl")
    tmp = os.path.join(HERE, "l181-wrapper-tmp")
    os.makedirs(tmp, exist_ok=True)
    for p in (W_RECS,):
        if os.path.exists(p):
            os.remove(p)

    # (a) ISOLATE THE COST LEDGER: snapshot + sha + remove
    ledger_snapshot = None
    ledger_sha_before = None
    if os.path.exists(COST_LOG):
        ledger_snapshot = open(COST_LOG, "rb").read()
        ledger_sha_before = hashlib.sha256(ledger_snapshot).hexdigest()
        os.remove(COST_LOG)
    fresh_spent_before = total_cost_so_far()   # F(0) — the ledger is gone

    try:
        # (b) rebuild the 200 new pilot ids from scratch into the TEMP path
        ids = list(range(NEW_FIRST_ID, NEW_FIRST_ID + PILOT_NEW_N))
        r = _build_new_ids(ids, "wrapper-pilot-new", W_RECS)
        # (c) timing-stripped byte-compare vs the registered new records
        rebuilt = [json.loads(x) for x in open(W_RECS) if x.strip()]
        registered_lines = []
        with open(NEW_RECS) as f:
            for i, line in enumerate(f):
                if i >= PILOT_NEW_N:
                    break
                registered_lines.append(json.loads(line))
        recs_equal = (len(rebuilt) == len(registered_lines)
                      == PILOT_NEW_N) and all(
            json.dumps(l178e._strip_record_timing(a), sort_keys=True)
            == json.dumps(l178e._strip_record_timing(b), sort_keys=True)
            for a, b in zip(rebuilt, registered_lines))
        # (d) l1/l2 re-run on the COMBINED cohort into TEMP outputs
        eng, _ = l155.load_engine()
        recs = l178e.load_records(COMB_RECS)
        clean = l155.clean_denominator(recs)
        m = _run_l1l2(eng, recs, clean, "wrapper", subdir=tmp)
        f = (os.path.join(HERE, "l181-grid-l1.json"),
             os.path.join(HERE, "l181-grid-l1-lines.jsonl"),
             os.path.join(HERE, "l181-grid-l2.json"))
        l1_ok, l2_ok, lines_ok = _compare_l1l2_vs_frozen(m, f)
    finally:
        # (e) restore the ledger BYTE-EXACT (sha asserted), remove temps
        if ledger_snapshot is not None:
            open(COST_LOG, "wb").write(ledger_snapshot)
            assert hashlib.sha256(
                open(COST_LOG, "rb").read()).hexdigest() == ledger_sha_before
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)
        if os.path.exists(W_RECS):
            os.remove(W_RECS)

    ledger_restored_sha = _sha(COST_LOG) if os.path.exists(COST_LOG) else None
    verdict = ("PASS" if (recs_equal and l1_ok and l2_ok and lines_ok
                          and fresh_spent_before == 0
                          and ledger_restored_sha == ledger_sha_before)
               else "DIVERGENCE-REPORTED")
    out = {
        "wrapper_note": ("the close re-run with the cost ledger ISOLATED "
                         "(the λ172 §12.2 dated lesson, the λ178/λ177 "
                         "twice-confirmed pattern): the ledger was "
                         "SNAPSHOTTED + REMOVED before the re-run (any "
                         "cost read FRESH — 0); the 200 new pilot ids "
                         "rebuilt from scratch into a TEMP path (the "
                         "pilot-scale rebuild is the λ178-declared "
                         "cost-bounded descope idiom — the full-1,000 "
                         "rebuild would cost ≈ +7.5 CPU-min and is "
                         "never pre-empted); l1/l2 re-run on the "
                         "COMBINED cohort; the ledger restored "
                         "BYTE-EXACT (sha asserted), the wrapper cost "
                         "appended after the restore"),
        "cost_ledger_isolated": ledger_snapshot is not None,
        "cost_ledger_sha_before": ledger_sha_before,
        "cost_ledger_sha_after_restore": ledger_restored_sha,
        "cost_ledger_restored_byte_exact": (
            ledger_restored_sha == ledger_sha_before),
        "fresh_spent_before_s": str(fresh_spent_before),
        "pilot_records_rebuilt": len(rebuilt),
        "pilot_records_equal_mod_timing": recs_equal,
        "l1_byte_identical_mod_cpu": l1_ok,
        "l2_byte_identical_mod_cpu": l2_ok,
        "lines_jsonl_byte_identical": lines_ok,
        "wrapper_VERDICT": verdict,
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l181-wrapper.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("wrapper", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True,
                    choices=["pins", "pilot", "cohort", "join", "l1",
                             "l2", "secondary", "det", "wrapper"])
    args = ap.parse_args()
    {"pins": stage_pins, "pilot": stage_pilot, "cohort": stage_cohort,
     "join": stage_join, "l1": stage_l1, "l2": stage_l2,
     "secondary": stage_secondary, "det": stage_det,
     "wrapper": stage_wrapper,
     }[args.stage]()


if __name__ == "__main__":
    main()
