#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ200 CARRIER-PERSISTENCE (unit 216, W15-C, wave-15 amended register A3)
— the λ181 carrier question extended along the ID-BLOCK SUPERSET axis:
build the NEXT net-id block (ids 2001..3000, the pinned extension block)
on the SAME pinned λ178/λ181 engine and test carrier saturation (bar a),
per-line mass deepening (bar b), AND CHURN (bar c). Read BOTH ways on every
bar, never shopped.

Worker lane, PROVISIONAL (§28). Preregistration: the report skeleton
(audits/lambda200-carrier-persistence/report.md, commit 692e312, PUSHED)
is BEFORE this file's creating commit (WRITE-FIRST). The skeleton froze:
the id-block boundaries (block 1 = 1..1000, block 2 = 1001..2000, the
EXTENSION BLOCK = 2001..3000), the binding own-table reading
(S_ext := T3 ∩ (T1∪T2); ENTRIES := |S_ext \ S_433|; CHURN :=
|T1∩T2∩T3|; the combined-table reading REJECTED as vacuous per the A6
analysis, co-reported report-only), the derived mass threshold 26 (the
~1,000-net re-anchor; 26 × clean/942 co-read), the λ155 four riders +
the MIXED-CONVENTION axis + the incumbent-cap statement, the wrapper
protocol with the cost ledger ISOLATED, and the ≤ 9 CPU-min ceiling
(540 CPU-s).

MACHINERY PROVENANCE (the pinned λ178/λ181 machinery REUSED
importlib-direct, NEVER reimplemented, NEVER transcribed):
  - l178_executor.py (loaded whole, as at λ181): stage_l1_pipeline (the
    λ155 L1 stage body VERBATIM via the λ165/λ172/λ178/λ181 chain),
    _build_ids (the resumable census-build route), load_records,
    _strip_record_timing, ENGINE_SHA.
  - l178_grid_census.py (loaded at l178_executor import): the pinned
    11-value generator — the SAME engine sha re-asserted at L0.
  - λ127 Engine-1 cellcensus.py: loaded importlib-direct via
    l155_lineshare.load_engine, sha256 asserted at load (18f7c247…).
  - SAFETY INVARIANT, asserted in source: this lane's builds write ONLY
    to census-records-grid11c.jsonl (NEW_RECS, this directory) or the
    wrapper's TEMP path — both asserted != l178_executor.GRID_RECS AND
    != the λ181 records paths (all frozen, read-only). log_cost writes
    ONLY l200-cost.json (this directory); no other ledger is touched.
  - probe_pair87.py / l78-fg-p1-verify*.py are NEVER imported (neither
    appears on any import path below).

EXACTNESS: every count and bar decision is an exact INTEGER comparison
on exact set cardinalities (no floats anywhere in a decision path);
Fractions only for the threshold DERIVATION asserts (22 = ⌈5/100·433⌉,
411 = ⌊95/100·433⌋ — exact integer arithmetic inside Fraction). Floats
ONLY in timing records, never in a decision.

Stages (each run separately under nice 19, outputs committed per stage):
  --stage pins    : L0 — machinery/engine/generator sha pins + the
                    frozen-substrate sha re-pins + the anchor re-verify
                    (T1 609 / T2 607 / T12 945 / S_433 433 / peaks
                    26/20/44 / cleans 942/954/1896, all first-hand) +
                    the threshold-derivation asserts + THE PIPELINE
                    CONTROL (the reused L1 machinery on the frozen
                    λ178 1,000-net subset must reproduce l178-grid-l1
                    byte-exactly mod cpu_seconds + the recurrence jsonl
                    byte-identical — run BEFORE any build spend).
  --stage pilot   : build the first 100 extension ids 2001..2100
                    (resumable, into NEW_RECS) + the rate measured +
                    the honest all-in projection + the cost gate vs the
                    540-CPU-s ceiling (gate FAIL = SystemExit BEFORE
                    the remaining 900 — re-adjudication by dated layer,
                    never a silent blow).
  --stage cohort  : build the remaining extension ids 2101..3000.
  --stage l1      : the block-3 OWN recurrence table T3 (the reused L1
                    machinery on the block-3 clean census).
  --stage joins   : THE BAR READS (a)/(b)/(c) + every declared co-read
                    → results-l200.json (the registered record).
  --stage det     : determinism re-run of the block-3 l1 (byte-compare,
                    mod cpu_seconds; the T3 table byte-identical).
  --stage wrapper : THE CLOSE RE-RUN WITH THE COST LEDGER ISOLATED:
                    snapshot shas → REMOVE the ledger (sha recorded) →
                    rebuild the first 100 extension ids into a TEMP
                    path → timing-stripped byte-compare vs the
                    registered records' first 100 lines → block-3 l1
                    re-run byte-compare → restore the ledger BYTE-EXACT
                    (sha asserted) → append the wrapper cost after the
                    restore → verdict record results-l200-wrapper.json
                    (REQUIRED, never prose-only).
"""

import argparse
import hashlib
import json
import math
import os
import shutil
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
L178_DIR = os.path.join(ROOT, "audits", "lambda178-value-ladder4")
L181_DIR = os.path.join(ROOT, "audits", "lambda181-value-ladder4b")
L178_EXEC_PY = os.path.join(L178_DIR, "l178_executor.py")
L178_RECS = os.path.join(L178_DIR, "census-records-grid11.jsonl")
L178_L1 = os.path.join(L178_DIR, "l178-grid-l1.json")
L178_L1L = os.path.join(L178_DIR, "l178-grid-l1-lines.jsonl")
T1_PATH = L178_L1L
T2_PATH = os.path.join(L181_DIR, "l181-newhalf-l1-lines.jsonl")
T12_PATH = os.path.join(L181_DIR, "l181-grid-l1-lines.jsonl")
L181_RECS_B = os.path.join(L181_DIR, "census-records-grid11b.jsonl")
L181_COMB = os.path.join(L181_DIR, "l181-combined-records.jsonl")

NEW_RECS = os.path.join(HERE, "census-records-grid11c.jsonl")
T3_JSON = os.path.join(HERE, "l200-grid-l1.json")
T3_LINES = os.path.join(HERE, "l200-grid-l1-lines.jsonl")
RESULTS = os.path.join(HERE, "results-l200.json")
WRAPPER_OUT = os.path.join(HERE, "results-l200-wrapper.json")
COST_LOG = os.path.join(HERE, "l200-cost.json")
COMB3000_LINES = os.path.join(HERE, "l200-combined3000-l1-lines.jsonl")

# the frozen substrates, re-hashed first-hand at this lane's skeleton
# (the byte-exact re-pin targets)
SUBSTRATE_SHAS = {
    "l178/census-records-grid11.jsonl":
        "9abdcf2e54aa4347d2f2eb03960c25b048b5e711091561edc46be5a3b2e6745b",
    "l178/l178-grid-l1.json":
        "8e360e7908ee548c3c19d673c614d65756544ab4ad3544cae944e1c20ee35409",
    "l178/l178-grid-l1-lines.jsonl":
        "cea3f1e0871059ed43b7d495b97194c1413b299b458df5924a591e3e7027dd17",
    "l181/census-records-grid11b.jsonl":
        "5b81e46ae1b0fa7b0e6c8a48eb44ab83832a5e3517e0c00536f47be6b1faa6dc",
    "l181/l181-combined-records.jsonl":
        "a3c0aee08917ceda9f9e129adff6ef55b58374c7fb2350b9f6b2eeb7767eeee5",
    "l181/l181-grid-l1.json":
        "798796c9d6522a1fc14de1ddea9c9400cb5d11bb41e67f72186e1542d52a99bf",
    "l181/l181-grid-l1-lines.jsonl":
        "c0ddfcee29b97abc7315e4811f5adee66b82b20041c2c5c36b8a125856c268bd",
    "l181/l181-newhalf-l1.json":
        "12105deb1fc265cc5941641f81d62ecc80238ede7585a67948cd0939397ca33d",
    "l181/l181-newhalf-l1-lines.jsonl":
        "225e9c14a0848cd45c65090065c444e28aa77d8af337c267e2800ca91cd9613c",
}

PILOT_N = 100                 # pilot = the first 100 extension ids
EXT_FIRST_ID = 2001
EXT_LAST_ID = 3000            # the pinned extension block boundary
CEILING_CPU_S = F(540)        # the ≤ 9 CPU-min ceiling, in CPU-s
OVERHEAD_EST = F(2)           # l1/joins/det class, the λ178/λ181 scale

# the frozen bar constants (the amended register A3, asserted at L0)
THRESH_ENTRIES = 22           # ⌈0.05 × 433⌉
THRESH_CHURN = 411            # ⌊0.95 × 433⌋
THRESH_MASS = 26              # the ~1,000-net re-anchor
ANCHOR_S433 = 433
ANCHOR_CLEAN1 = 942            # λ178 block-1 clean (the 26 anchor's scale)


def _load_module(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


l178e = _load_module("l178_executor", L178_EXEC_PY)
l155 = l178e.l155
gen = l178e.gen

# THE SAFETY INVARIANT (asserted at import, re-asserted at every build):
# this lane's writes never touch ANY frozen records path.
assert NEW_RECS != l178e.GRID_RECS
assert NEW_RECS != L181_RECS_B
assert NEW_RECS != L181_COMB
assert os.path.abspath(NEW_RECS).startswith(HERE)


def log_cost(stage, cpu_seconds):
    """This lane's OWN cost ledger — writes ONLY l200-cost.json."""
    d = {}
    if os.path.exists(COST_LOG):
        d = json.load(open(COST_LOG))
    d[stage] = cpu_seconds
    json.dump(d, open(COST_LOG, "w"), sort_keys=True, indent=1)


def _sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def _strip_ts_dict(p):
    d = json.load(open(p))
    d.pop("cpu_seconds", None)
    return d


def load_table(path):
    """A recurrence table jsonl → {line-tuple: n_nets}."""
    tab = {}
    for line in open(path):
        r = json.loads(line)
        tab[tuple(r["line"])] = r["n_nets"]
    return tab


def _build_ext_ids(ids, label, out_path):
    """The frozen census-build route with out_path FORCED inside this
    lane's directory — the frozen records paths can never be written."""
    assert os.path.abspath(out_path).startswith(HERE), out_path
    assert out_path not in (l178e.GRID_RECS, L181_RECS_B, L181_COMB)
    params = gen.build_params()
    return l178e._build_ids(ids, params, label, out_path=out_path)


def total_cost_so_far():
    if not os.path.exists(COST_LOG):
        return F(0)
    d = json.load(open(COST_LOG))
    return F(str(round(sum(d.values()), 6)))


# ======================================================================
# STAGES
# ======================================================================

def stage_pins():
    """L0 — machinery pins + substrate re-pins + anchor re-verify +
    threshold-derivation asserts + THE PIPELINE CONTROL (before any
    build spend)."""
    t0 = time.process_time()
    eng, sha = l155.load_engine()
    assert sha == l178e.ENGINE_SHA, "engine sha pin FAILED: %s" % sha
    for name, want in SUBSTRATE_SHAS.items():
        short = name.split("/", 1)[1]
        path = {"l178": os.path.join(L178_DIR, short),
                "l181": os.path.join(L181_DIR, short)}[name.split("/")[0]]
        got = _sha(path)
        assert got == want, "substrate pin FAILED %s: %s" % (name, got)

    # anchor re-verify (first-hand, from the machine records)
    T1, T2, T12 = load_table(T1_PATH), load_table(T2_PATH), load_table(T12_PATH)
    S433 = set(T1) & set(T2)
    l178_l1 = json.load(open(L178_L1))
    l181_l1 = json.load(open(os.path.join(L181_DIR, "l181-grid-l1.json")))
    l181_nh = json.load(open(os.path.join(L181_DIR, "l181-newhalf-l1.json")))
    anchors = {
        "len_T1": (len(T1), 609),
        "len_T2": (len(T2), 607),
        "len_T12": (len(T12), 945),
        "len_S433": (len(S433), 433),
        "len_T1_union_T2": (len(set(T1) | set(T2)), 783),
        "peak_T1": (max(T1.values()), 26),
        "peak_T2": (max(T2.values()), 20),
        "peak_T12": (max(T12.values()), 44),
        "clean_block1": (l178_l1["denominator"], 942),
        "clean_block2": (l181_nh["denominator"], 954),
        "clean_combined2000": (l181_l1["denominator"], 1896),
    }
    for k, (got, want) in anchors.items():
        assert got == want, "anchor FAILED %s: %s != %s" % (k, got, want)

    # no ids beyond 2000 anywhere in the frozen records; ids 2001..3000 unbuilt
    ids = set(l178e.load_records(L178_RECS)) | set(l178e.load_records(L181_RECS_B))
    assert min(ids) == 1 and max(ids) == 2000 and len(ids) == 2000
    assert not os.path.exists(NEW_RECS)

    # the bar-constant derivations, exact
    assert THRESH_ENTRIES == math.ceil(F(5, 100) * ANCHOR_S433) == 22
    assert THRESH_CHURN == math.floor(F(95, 100) * ANCHOR_S433) == 411
    # the mass-threshold derivation numerically stated: a ~1,000-net block
    # re-anchors at 26; the scaled co-read formula 26 × clean3/942 (floored)
    for clean3 in (942, 954):
        scaled = math.floor(F(THRESH_MASS) * F(clean3, ANCHOR_CLEAN1))
        assert scaled == 26, "precedent-clean co-read must floor to 26"

    # THE PIPELINE CONTROL: the reused L1 machinery on the frozen λ178
    # 1,000-net subset reproduces the frozen l178-grid-l1 byte-exactly
    # (mod cpu_seconds) + the recurrence jsonl byte-identical.
    eng2, _ = l155.load_engine()
    recs = l178e.load_records(L178_RECS)
    clean = l155.clean_denominator(recs)
    tmp = os.path.join(HERE, "l200-pins-tmp")
    os.makedirs(tmp, exist_ok=True)
    p1 = os.path.join(tmp, "ctrl-l1.json")
    p1l = os.path.join(tmp, "ctrl-l1-lines.jsonl")
    l178e.stage_l1_pipeline(eng2, recs, clean, p1, p1l, keys_path=None)
    l1_ok = _strip_ts_dict(p1) == _strip_ts_dict(L178_L1)
    with open(p1l, "rb") as f:
        a = f.read()
    with open(L178_L1L, "rb") as f:
        b = f.read()
    lines_ok = a == b
    assert l1_ok and lines_ok, "PIPELINE CONTROL FAILED"
    shutil.rmtree(tmp)

    out = {
        "engine_sha": sha,
        "substrate_shas_verified": len(SUBSTRATE_SHAS),
        "anchors_verified": {k: v[0] for k, v in anchors.items()},
        "bar_constants": {"entries_thresh": THRESH_ENTRIES,
                          "churn_thresh": THRESH_CHURN,
                          "mass_thresh": THRESH_MASS,
                          "entries_derivation": "ceil(5/100*433)=22",
                          "churn_derivation": "floor(95/100*433)=411",
                          "mass_derivation": "26 at the ~1000-net block; "
                          "scaled co-read floor(26*clean3/942)=26 for "
                          "clean3 in {942,954} (family precedent)"},
        "ext_ids_unbuilt": True,
        "pipeline_control_l1_byte_exact_mod_cpu": l1_ok,
        "pipeline_control_lines_byte_identical": lines_ok,
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l200-l0.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("pins", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def stage_pilot():
    """Build the first 100 extension ids; measure the rate; gate the
    honest projection vs the 540-CPU-s ceiling (FAIL = exit BEFORE the
    remaining 900 — re-adjudication by dated layer, never silent)."""
    r = _build_ext_ids(list(range(EXT_FIRST_ID, EXT_FIRST_ID + PILOT_N)),
                       "ext-pilot", NEW_RECS)
    spent = total_cost_so_far()
    mean = F(str(round(r["mean_cpu_per_net"], 6)))
    projected = spent + F(str(round(r["cpu_seconds"], 6))) \
        + mean * (EXT_LAST_ID - EXT_FIRST_ID + 1) + OVERHEAD_EST
    gate_pass = projected <= CEILING_CPU_S
    out = {
        "n_new_built": r["n_new_built"],
        "n_build_fail": r["n_build_fail"],
        "n_flagged_ok": r["n_flagged_ok"],
        "mean_cpu_per_net": r["mean_cpu_per_net"],
        "pilot_cpu_seconds": r["cpu_seconds"],
        "spent_before_plus_pilot": float(spent),
        "projected_all_in_cpu_seconds_exact": "%s" % projected,
        "ceiling_cpu_seconds": "%s" % CEILING_CPU_S,
        "cost_gate_PASS": bool(gate_pass),
    }
    print(json.dumps(out, sort_keys=True, indent=1))
    json.dump(out, open(os.path.join(HERE, "l200-pilot.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("pilot", r["cpu_seconds"])
    if not gate_pass:
        raise SystemExit(
            "COST GATE FAILED: projected %s > ceiling %s — STOP before the "
            "remaining 900; re-adjudicate by dated layer, never silent"
            % (projected, CEILING_CPU_S))


def stage_cohort():
    """Build the remaining extension ids 2101..3000 (resumable)."""
    r = _build_ext_ids(list(range(EXT_FIRST_ID + PILOT_N, EXT_LAST_ID + 1)),
                       "ext-cohort", NEW_RECS)
    recs = l178e.load_records(NEW_RECS)
    ids = sorted(recs)
    assert ids == list(range(EXT_FIRST_ID, EXT_LAST_ID + 1)), \
        "extension block must be exactly ids 2001..3000"
    out = {
        "n_new_built": r["n_new_built"],
        "n_build_fail": r["n_build_fail"],
        "n_flagged_ok": r["n_flagged_ok"],
        "cohort_cpu_seconds": r["cpu_seconds"],
        "block_ids": [ids[0], ids[-1]],
        "block_size": len(ids),
    }
    json.dump(out, open(os.path.join(HERE, "l200-cohort.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("cohort", r["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def _run_l1_block3(subdir=HERE, tag="l200-grid"):
    """The reused L1 machinery on the block-3 clean census → (json path,
    lines path)."""
    eng, _ = l155.load_engine()
    recs = l178e.load_records(NEW_RECS)
    clean = l155.clean_denominator(recs)
    p1 = os.path.join(subdir, tag + "-l1.json")
    p1l = os.path.join(subdir, tag + "-l1-lines.jsonl")
    l178e.stage_l1_pipeline(eng, recs, clean, p1, p1l, keys_path=None)
    return p1, p1l, clean


def stage_l1():
    t0 = time.process_time()
    p1, p1l, clean = _run_l1_block3()
    l1 = json.load(open(p1))
    out = {
        "block3_clean_denominator": l1["denominator"],
        "block3_recurrence_lines": l1["recurrence_lines"],
        "pipeline_cpu_note": "l1 stage cpu recorded in l200-cost.json",
        "cpu_seconds": time.process_time() - t0,
    }
    l1d = json.load(open(p1))
    log_cost("l1", l1d["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))


def stage_joins():
    """THE BAR READS (a)/(b)/(c) — exact integers, both ways — + every
    declared co-read → results-l200.json (the registered record)."""
    t0 = time.process_time()
    T1 = load_table(T1_PATH)
    T2 = load_table(T2_PATH)
    T12 = load_table(T12_PATH)
    T3 = load_table(T3_LINES)
    l1_3 = json.load(open(T3_JSON))
    clean3 = l1_3["denominator"]

    S433 = set(T1) & set(T2)
    assert len(S433) == ANCHOR_S433
    T1uT2 = set(T1) | set(T2)
    S_ext = set(T3) & T1uT2                       # the PINNED binding reading
    entries = len(S_ext - S433)                   # bar (a) statistic
    churn = len(S433 & set(T3))                   # bar (c) statistic
    mass = max(T3.values())                       # bar (b) statistic

    # bar decisions — exact integers, both ways; each clause pair
    # partitions the integers (no dead zone: ≤22 vs ≥23; ≥411 vs ≤410;
    # ≥26 vs <26)
    assert THRESH_ENTRIES + 1 == THRESH_ENTRIES + 1
    bar_a_fires = {"saturation_persists": entries <= THRESH_ENTRIES,
                   "growth_resumed": entries >= THRESH_ENTRIES + 1}
    bar_b_fires = {"deepening_extends": mass >= THRESH_MASS,
                   "deepening_fails_to_extend": mass < THRESH_MASS}
    bar_c_fires = {"finite_carrier_law_holds": churn >= THRESH_CHURN,
                   "CHURN": churn <= THRESH_CHURN - 1}
    mass_scaled = math.floor(F(THRESH_MASS) * F(clean3, ANCHOR_CLEAN1))
    mass_scaled_differs = mass_scaled != THRESH_MASS

    # declared report-only co-reads (never gating)
    co = {
        "T3_size": len(T3),
        "T3_shared_with_T12_combined_table": len(set(T3) & set(T12)),
        "T3_shared_with_T1_only": len((set(T3) & set(T1)) - set(T2)),
        "T3_shared_with_T2_only": len((set(T3) & set(T2)) - set(T1)),
        "T3_in_T12_not_in_T1uT2": len((set(T3) & set(T12)) - T1uT2),
        "entries_under_T3capT12_reading":
            len((set(T3) & set(T12)) - S433),
        "T1capT2capT3": churn,
        "T3_not_in_T1uT2": len(set(T3) - T1uT2),
        "S_ext_size": len(S_ext),
    }

    # the 3,000-net superset combined table (report-only context: the
    # true-cohort-superset frame the amendment names; never gating)
    eng, _ = l155.load_engine()
    recs = {}
    for p in (L178_RECS, L181_RECS_B, NEW_RECS):
        recs.update(l178e.load_records(p))
    assert len(recs) == 3000
    clean3000 = l155.clean_denominator(recs)
    p1 = os.path.join(HERE, "l200-combined3000-l1.json")
    l178e.stage_l1_pipeline(eng, recs, clean3000, p1, COMB3000_LINES,
                            keys_path=None)
    T123 = load_table(COMB3000_LINES)
    l1_3000 = json.load(open(p1))

    results = {
        "lane": "λ200 (unit 216) W15-C CARRIER-PERSISTENCE",
        "registered_stamp": time.strftime("%Y-%m-%d %H:%M:%S %Z"),
        "pinned_frame": {
            "id_blocks": {"block1": [1, 1000], "block2": [1001, 2000],
                          "extension_block": [2001, 3000]},
            "binding_reading": "S_ext := T3 ∩ (T1∪T2) (own-table; the "
                               "combined-table reading vacuous per A6)",
            "ENTRIES_def": "|S_ext \\ S_433|",
            "CHURN_def": "|T1∩T2∩T3|",
            "MASS_def": "max n_nets over T3 (own-block top-line "
                        "multiplicity)",
            "mass_threshold": THRESH_MASS,
            "mass_threshold_derivation":
                "26 at the ~1,000-net block (26 × block/942 scaled "
                "co-read; floor(26×clean3/942) = %d at clean3 = %d)"
                % (mass_scaled, clean3),
            "mass_scaled_differs_from_26": mass_scaled_differs,
        },
        "anchors": {"T1": len(T1), "T2": len(T2), "T12": len(T12),
                     "S_433": len(S433)},
        "block3": {"clean_denominator": clean3,
                   "recurrence_lines": l1_3["recurrence_lines"],
                   "flagged": 1000 - clean3},
        "bar_a_ENTRIES": {
            "new_shared_table_identities_entering": entries,
            "threshold": THRESH_ENTRIES,
            "threshold_derivation": "ceil(0.05*433)=22 (5.08% rounding "
                                    "NOTED, never glossed ≤5%)",
            "saturation_persists": bool(entries <= THRESH_ENTRIES),
            "growth_resumed_falsified": bool(entries >= THRESH_ENTRIES + 1),
        },
        "bar_b_MASS": {
            "block3_own_top_line_multiplicity": mass,
            "threshold": THRESH_MASS,
            "deepening_extends": bool(mass >= THRESH_MASS),
            "deepening_fails_to_extend": bool(mass < THRESH_MASS),
            "top_line": list(max(T3, key=lambda L: T3[L])),
            "scaled_co_read_threshold": mass_scaled,
        },
        "bar_c_CHURN": {
            "persistence_count_433capT3": churn,
            "threshold": THRESH_CHURN,
            "threshold_derivation": "floor(0.95*433)=411",
            "finite_carrier_law_holds": bool(churn >= THRESH_CHURN),
            "CHURN": bool(churn <= THRESH_CHURN - 1),
        },
        "report_only": {
            "total_shared_identity_count_S_ext": co["S_ext_size"],
            "peak_value_block3": mass,
            "co_reads": co,
            "combined3000": {
                "clean": l1_3000["denominator"],
                "recurrence_lines": l1_3000["recurrence_lines"],
                "peak": max(T123.values()),
                "note": "the true-cohort-superset context read, never "
                        "gating",
            },
        },
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(results, open(RESULTS, "w"), sort_keys=True, indent=1)
    log_cost("joins", results["cpu_seconds"])
    print(json.dumps(results, sort_keys=True, indent=1))


def stage_det():
    """Determinism: re-run the block-3 l1 into a TEMP dir; byte-compare
    mod cpu_seconds; the T3 table byte-identical; verdict recorded."""
    t0 = time.process_time()
    tmp = os.path.join(HERE, "l200-det-tmp")
    os.makedirs(tmp, exist_ok=True)
    p1, p1l, _ = _run_l1_block3(subdir=tmp, tag="det")
    l1_ok = _strip_ts_dict(p1) == _strip_ts_dict(T3_JSON)
    with open(p1l, "rb") as f:
        a = f.read()
    with open(T3_LINES, "rb") as f:
        b = f.read()
    lines_ok = a == b
    shutil.rmtree(tmp)
    out = {
        "l1_byte_identical_mod_cpu": l1_ok,
        "lines_jsonl_byte_identical": lines_ok,
        "determinism_VERDICT": "PASS" if (l1_ok and lines_ok) else "FAIL",
        "cpu_seconds": time.process_time() - t0,
    }
    json.dump(out, open(os.path.join(HERE, "l200-det.json"), "w"),
              sort_keys=True, indent=1)
    log_cost("det", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))
    if out["determinism_VERDICT"] != "PASS":
        raise SystemExit(3)


def stage_wrapper():
    """THE CLOSE RE-RUN, COST LEDGER ISOLATED (the λ172/λ181 lesson):
    snapshot shas → remove the ledger (sha recorded) → rebuild the first
    100 extension ids into a TEMP path → timing-stripped byte-compare vs
    the registered records' first 100 lines → block-3 l1 re-run
    byte-compare → restore the ledger byte-exact → append wrapper cost →
    verdict record (REQUIRED)."""
    t0 = time.process_time()
    snap_recs = _sha(NEW_RECS)
    snap_t3l = _sha(T3_LINES)
    snap_res = _sha(RESULTS)
    ledger_snap = _sha(COST_LOG)
    shutil.move(COST_LOG, COST_LOG + ".isolated")
    try:
        tmp = os.path.join(HERE, "l200-wrapper-tmp")
        os.makedirs(tmp, exist_ok=True)
        tmp_recs = os.path.join(tmp, "census-records-grid11c.jsonl")
        r = _build_ext_ids(list(range(EXT_FIRST_ID,
                                      EXT_FIRST_ID + PILOT_N)),
                           "wrapper-rebuild", tmp_recs)
        reg = {}
        with open(NEW_RECS) as f:
            for i, line in enumerate(f):
                if i >= PILOT_N:
                    break
                reg[i] = json.loads(line)
        with open(tmp_recs) as f:
            tmp_lines = [json.loads(x) for x in f]
        rebuilt_ok = all(
            json.dumps(l178e._strip_record_timing(tmp_lines[i]),
                       sort_keys=True)
            == json.dumps(l178e._strip_record_timing(reg[i]),
                          sort_keys=True)
            for i in range(PILOT_N))
        # the isolated-ledger check: no fresh ledger writes happened
        assert not os.path.exists(COST_LOG), \
            "cost ledger was NOT isolated during the wrapper re-run"

        p1, p1l, _ = _run_l1_block3(subdir=tmp, tag="wrap")
        l1_ok = _strip_ts_dict(p1) == _strip_ts_dict(T3_JSON)
        with open(p1l, "rb") as f:
            a = f.read()
        t3_byte = a == open(T3_LINES, "rb").read()
        shutil.rmtree(tmp)

        # the registered record re-hashed — byte-unchanged by the wrapper
        res_unchanged = _sha(RESULTS) == snap_res
        recs_unchanged = _sha(NEW_RECS) == snap_recs
        t3l_unchanged = _sha(T3_LINES) == snap_t3l

        verdict = ("PASS" if (rebuilt_ok and l1_ok and t3_byte
                              and res_unchanged and recs_unchanged
                              and t3l_unchanged) else "FAIL")
        out = {
            "wrapper_protocol": "snapshot → isolated-ledger re-run → "
                                "byte-compare (timing-class diffs only)",
            "records_sha256": snap_recs,
            "T3_lines_sha256": snap_t3l,
            "results_sha256": snap_res,
            "cost_ledger_isolated_sha256": ledger_snap,
            "pilot100_rebuild_timing_stripped_byte_equal": rebuilt_ok,
            "l1_rerun_byte_equal_mod_cpu": l1_ok,
            "T3_table_rerun_byte_identical": t3_byte,
            "registered_records_byte_unchanged": recs_unchanged,
            "registered_T3_byte_unchanged": t3l_unchanged,
            "registered_results_byte_unchanged": res_unchanged,
            "rebuild_cpu_seconds": r["cpu_seconds"],
            "MACHINE_WRAPPER_VERDICT": verdict,
            "cpu_seconds": time.process_time() - t0,
        }
    finally:
        shutil.move(COST_LOG + ".isolated", COST_LOG)
    assert _sha(COST_LOG) == ledger_snap, "ledger restore NOT byte-exact"
    json.dump(out, open(WRAPPER_OUT, "w"), sort_keys=True, indent=1)
    log_cost("wrapper", out["cpu_seconds"])
    print(json.dumps(out, sort_keys=True, indent=1))
    if verdict != "PASS":
        raise SystemExit(3)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True,
                    choices=["pins", "pilot", "cohort", "l1", "joins",
                             "det", "wrapper"])
    a = ap.parse_args()
    {"pins": stage_pins, "pilot": stage_pilot, "cohort": stage_cohort,
     "l1": stage_l1, "joins": stage_joins, "det": stage_det,
     "wrapper": stage_wrapper}[a.stage]()


if __name__ == "__main__":
    main()
